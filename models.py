# models.py
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
import uuid

db = SQLAlchemy()

VALID_NODE_STATUSES = {"not_started", "in_progress", "done", "skipped"}
VALID_PROJECT_STATUSES = {"not_started", "started", "done"}


class User(UserMixin, db.Model):
    """Registered user account."""
    __tablename__ = "users"
    id         = db.Column(db.Integer, primary_key=True)
    username   = db.Column(db.String(80),  unique=True, nullable=False)
    email      = db.Column(db.String(120), unique=True, nullable=False)
    password   = db.Column(db.String(256), nullable=False)  # bcrypt hash via werkzeug
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    progress      = db.relationship("Progress",       backref="user", lazy=True, cascade="all, delete-orphan")
    roadmaps      = db.relationship("RoadmapHistory", backref="user", lazy=True, cascade="all, delete-orphan")
    node_progress = db.relationship("NodeProgress",   backref="user", lazy=True, cascade="all, delete-orphan")
    user_projects = db.relationship("UserProject",    backref="user_parent", lazy=True, cascade="all, delete-orphan")
    study_schedules = db.relationship("StudySchedule", backref="user", lazy=True, cascade="all, delete-orphan")
    skill_quiz_attempts = db.relationship("SkillQuizAttempt", backref="user", lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User {self.username}>"


class RoadmapHistory(db.Model):
    """One roadmap per user session (goal + level combo)."""
    __tablename__ = "roadmap_history"
    id            = db.Column(db.Integer, primary_key=True)
    user_id       = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    goal          = db.Column(db.String(200), nullable=False)
    level         = db.Column(db.String(50),  nullable=False)
    duration      = db.Column(db.String(50),  nullable=False)
    hours_per_day = db.Column(db.Integer,     nullable=False, default=2)
    source        = db.Column(db.String(20),  nullable=False, default="curated")  # curated | ai | ai_cached
    roadmap_json  = db.Column(db.Text,        nullable=False)
    status        = db.Column(db.String(20),  nullable=False, default="active")   # active | paused | completed
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    progress      = db.relationship("Progress",     backref="roadmap", lazy=True, cascade="all, delete-orphan")
    node_progress = db.relationship("NodeProgress", backref="roadmap", lazy=True, cascade="all, delete-orphan")
    user_projects = db.relationship("UserProject",   backref="roadmap_parent", lazy=True, cascade="all, delete-orphan")
    study_schedules = db.relationship("StudySchedule", backref="roadmap", lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<RoadmapHistory {self.goal} — {self.level}>"


class CachedRoadmap(db.Model):
    """
    Stores AI-generated roadmaps permanently (new nodes[] format).
    Cache key = normalised goal + level.
    When a second user enters the same career, AI is NOT called —
    the validated cached version is returned instantly.
    """
    __tablename__ = "cached_roadmaps"
    id           = db.Column(db.Integer, primary_key=True)
    cache_key    = db.Column(db.String(300), unique=True, nullable=False)
    goal         = db.Column(db.String(200), nullable=False)
    level        = db.Column(db.String(50),  nullable=False)
    roadmap_json = db.Column(db.Text,        nullable=False)
    hit_count    = db.Column(db.Integer,     default=1)
    created_at   = db.Column(db.DateTime, default=datetime.utcnow)
    last_used_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<CachedRoadmap {self.goal}|{self.level} hits={self.hit_count}>"


class Progress(db.Model):
    """
    Legacy per-skill boolean progress (kept for backward compatibility).
    New code uses NodeProgress; old saved roadmaps still read this table.
    """
    __tablename__ = "progress"
    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.Integer, db.ForeignKey("users.id"),           nullable=False)
    roadmap_id = db.Column(db.Integer, db.ForeignKey("roadmap_history.id"), nullable=False)
    skill_name = db.Column(db.String(200), nullable=False)
    completed  = db.Column(db.Boolean, default=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint("user_id", "roadmap_id", "skill_name", name="uq_user_roadmap_skill"),
    )

    def __repr__(self):
        return f"<Progress {self.skill_name} — {'done' if self.completed else 'pending'}>"


class NodeProgress(db.Model):
    """
    Per-node status for the new interactive roadmap UI.
    status: not_started | in_progress | done | skipped
    One row per (user, roadmap, node); UPSERT on conflict.
    """
    __tablename__ = "node_progress"
    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.Integer, db.ForeignKey("users.id"),           nullable=False)
    roadmap_id = db.Column(db.Integer, db.ForeignKey("roadmap_history.id"), nullable=False)
    node_id    = db.Column(db.String(200), nullable=False)
    status     = db.Column(db.String(20),  nullable=False, default="not_started")
    updated_at = db.Column(db.DateTime,    default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint("user_id", "roadmap_id", "node_id", name="uq_user_roadmap_node"),
    )

    def __repr__(self):
        return f"<NodeProgress node={self.node_id} status={self.status}>"


class ProjectSuggestion(db.Model):
    """
    Cached project suggestions for a topic or capstone level.
    Ensures Groq AI is called at most once per (career, level, node_title).
    """
    __tablename__ = "project_suggestions"
    id            = db.Column(db.Integer, primary_key=True)
    career        = db.Column(db.String(200), nullable=False)
    level         = db.Column(db.String(50),  nullable=False)
    node_title    = db.Column(db.String(200), nullable=False)
    projects_json = db.Column(db.Text,        nullable=False)
    source        = db.Column(db.String(20),  nullable=False, default="ai")  # ai | fallback
    created_at    = db.Column(db.DateTime,    default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint("career", "level", "node_title", name="uq_project_career_level_title"),
    )

    def __repr__(self):
        return f"<ProjectSuggestion {self.career}|{self.node_title}>"


class UserProject(db.Model):
    """
    Tracks a user's progress on an individual project suggestion (index 0, 1, or 2).
    status: not_started | started | done
    github_url: nullable string starting with https://github.com/
    """
    __tablename__ = "user_projects"
    id            = db.Column(db.Integer, primary_key=True)
    user_id       = db.Column(db.Integer, db.ForeignKey("users.id"),           nullable=False)
    roadmap_id    = db.Column(db.Integer, db.ForeignKey("roadmap_history.id"), nullable=False)
    node_id       = db.Column(db.String(200), nullable=False)
    project_index = db.Column(db.Integer,     nullable=False)  # 0, 1, or 2
    status        = db.Column(db.String(20),  nullable=False, default="not_started")  # not_started | started | done
    github_url    = db.Column(db.String(300), nullable=True)
    updated_at    = db.Column(db.DateTime,    default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint("user_id", "roadmap_id", "node_id", "project_index", name="uq_user_roadmap_node_project"),
        db.Index("idx_user_projects_lookup", "user_id", "roadmap_id"),
    )

    def __repr__(self):
        return f"<UserProject user={self.user_id} rm={self.roadmap_id} node={self.node_id} idx={self.project_index} status={self.status}>"


class StudySchedule(db.Model):
    """A weekly study plan explicitly approved by its owner."""
    __tablename__ = "study_schedules"
    id          = db.Column(db.Integer, primary_key=True)
    user_id     = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    roadmap_id  = db.Column(db.Integer, db.ForeignKey("roadmap_history.id"), nullable=False)
    schedule_json = db.Column(db.Text, nullable=False)
    approved_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (
        db.Index("idx_study_schedules_lookup", "user_id", "roadmap_id", "approved_at"),
    )

    def __repr__(self):
        return f"<StudySchedule user={self.user_id} roadmap={self.roadmap_id} id={self.id}>"


class SkillQuizAttempt(db.Model):
    """Private server-side quiz questions and answer key for one user attempt."""
    __tablename__ = "skill_quiz_attempts"
    id             = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id        = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    goal           = db.Column(db.String(200), nullable=False)
    questions_json = db.Column(db.Text, nullable=False)
    expires_at     = db.Column(db.DateTime, nullable=False)
    completed_at   = db.Column(db.DateTime, nullable=True)
    created_at     = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (
        db.Index("idx_skill_quiz_user_expiry", "user_id", "expires_at"),
    )

    def __repr__(self):
        return f"<SkillQuizAttempt user={self.user_id} id={self.id}>"
