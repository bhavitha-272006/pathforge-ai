# roadmaps.py
# 16 careers x 3 levels (beginner / intermediate / advanced) = 48 curated roadmaps
# Data format: {career, level, duration, hours_per_day, source, nodes: [{id, t, time, d, res, subs}]}

FRONTEND = {
    "beginner": {
        "career": "Frontend Developer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "fe-b-0",
                "t": "HTML Basics",
                "time": "1 week",
                "d": "Build a personal profile page \u00b7 Create a registration form",
                "res": [
                    [
                        "MDN HTML Guide",
                        "https://developer.mozilla.org/en-US/docs/Learn/HTML"
                    ],
                    [
                        "W3Schools HTML",
                        "https://www.w3schools.com/html/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-b-0-0",
                        "t": "Tags & structure",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-0-1",
                        "t": "Forms",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-0-2",
                        "t": "Tables",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-0-3",
                        "t": "Semantic HTML",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-b-1",
                "t": "CSS Fundamentals",
                "time": "2 weeks",
                "d": "Style your profile page \u00b7 Build a responsive card layout",
                "res": [
                    [
                        "CSS Tricks",
                        "https://css-tricks.com/"
                    ],
                    [
                        "Flexbox Froggy",
                        "https://flexboxfroggy.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-b-1-0",
                        "t": "Selectors",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-1-1",
                        "t": "Box model",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-1-2",
                        "t": "Flexbox",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-1-3",
                        "t": "Colors & fonts",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-b-2",
                "t": "JavaScript Basics",
                "time": "3 weeks",
                "d": "Build a to-do list \u00b7 Create a simple calculator",
                "res": [
                    [
                        "JavaScript.info",
                        "https://javascript.info/"
                    ],
                    [
                        "Eloquent JavaScript (free)",
                        "https://eloquentjavascript.net/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-b-2-0",
                        "t": "Variables",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-2-1",
                        "t": "Functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-2-2",
                        "t": "DOM manipulation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-2-3",
                        "t": "Events",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-b-3",
                "t": "Responsive Design",
                "time": "1 week",
                "d": "Make your portfolio fully responsive",
                "res": [
                    [
                        "Responsive Web Design - freeCodeCamp",
                        "https://www.freecodecamp.org/learn/2022/responsive-web-design/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-b-3-0",
                        "t": "Media queries",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-3-1",
                        "t": "Mobile-first",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-3-2",
                        "t": "Viewport units",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-b-4",
                "t": "Git & GitHub",
                "time": "1 week",
                "d": "Push your portfolio to GitHub \u00b7 Deploy using GitHub Pages",
                "res": [
                    [
                        "Git Handbook",
                        "https://guides.github.com/introduction/git-handbook/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-b-4-0",
                        "t": "Init, commit, push",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-4-1",
                        "t": "Branching",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-b-4-2",
                        "t": "GitHub Pages",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Frontend Developer"
    },
    "intermediate": {
        "career": "Frontend Developer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "fe-i-0",
                "t": "Advanced CSS & Animations",
                "time": "1 week",
                "d": "Build an animated landing page",
                "res": [
                    [
                        "CSS Grid Garden",
                        "https://cssgridgarden.com/"
                    ],
                    [
                        "Animista",
                        "https://animista.net/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-i-0-0",
                        "t": "CSS Grid",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-0-1",
                        "t": "Custom properties",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-0-2",
                        "t": "Keyframes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-0-3",
                        "t": "Transitions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-i-1",
                "t": "React.js",
                "time": "5 weeks",
                "d": "Build a weather app \u00b7 Create a multi-page React portfolio",
                "res": [
                    [
                        "React Official Docs",
                        "https://react.dev/"
                    ],
                    [
                        "Scrimba React Course",
                        "https://scrimba.com/learn/learnreact"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-i-1-0",
                        "t": "Components",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-1-1",
                        "t": "Props & State",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-1-2",
                        "t": "Hooks",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-1-3",
                        "t": "React Router",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-1-4",
                        "t": "Context API",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-i-2",
                "t": "API Integration",
                "time": "1 week",
                "d": "Build a movie search app using OMDB API",
                "res": [
                    [
                        "RapidAPI Learn",
                        "https://rapidapi.com/learn"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-i-2-0",
                        "t": "fetch / axios",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-2-1",
                        "t": "REST APIs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-2-2",
                        "t": "JSON handling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-2-3",
                        "t": "Async/Await",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-i-3",
                "t": "State Management",
                "time": "2 weeks",
                "d": "Add Redux to your weather app",
                "res": [
                    [
                        "Redux Toolkit Docs",
                        "https://redux-toolkit.js.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-i-3-0",
                        "t": "Redux Toolkit",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-3-1",
                        "t": "Zustand",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-3-2",
                        "t": "Local vs global state",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-i-4",
                "t": "Testing & Deployment",
                "time": "1 week",
                "d": "Write unit tests \u00b7 Deploy React app to Vercel",
                "res": [
                    [
                        "Testing Library Docs",
                        "https://testing-library.com/docs/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-i-4-0",
                        "t": "Jest basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-4-1",
                        "t": "React Testing Library",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-i-4-2",
                        "t": "Netlify / Vercel deploy",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Frontend Developer"
    },
    "advanced": {
        "career": "Frontend Developer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "fe-a-0",
                "t": "TypeScript",
                "time": "2 weeks",
                "d": "Convert a React project to TypeScript",
                "res": [
                    [
                        "TypeScript Handbook",
                        "https://www.typescriptlang.org/docs/handbook/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-a-0-0",
                        "t": "Types & interfaces",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-0-1",
                        "t": "Generics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-0-2",
                        "t": "Strict mode",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-0-3",
                        "t": "TS with React",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-a-1",
                "t": "Next.js",
                "time": "4 weeks",
                "d": "Build a blog with Next.js and MDX",
                "res": [
                    [
                        "Next.js Learn",
                        "https://nextjs.org/learn"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-a-1-0",
                        "t": "SSR vs SSG",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-1-1",
                        "t": "App Router",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-1-2",
                        "t": "API routes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-1-3",
                        "t": "Image optimization",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-a-2",
                "t": "Performance Optimization",
                "time": "2 weeks",
                "d": "Achieve 90+ Lighthouse score on your app",
                "res": [
                    [
                        "Web.dev Performance",
                        "https://web.dev/performance/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-a-2-0",
                        "t": "Lazy loading",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-2-1",
                        "t": "Code splitting",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-2-2",
                        "t": "Web Vitals",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-2-3",
                        "t": "Lighthouse audits",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-a-3",
                "t": "Micro-frontends & Design Systems",
                "time": "3 weeks",
                "d": "Build a Storybook component library",
                "res": [
                    [
                        "Storybook Docs",
                        "https://storybook.js.org/docs/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-a-3-0",
                        "t": "Module federation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-3-1",
                        "t": "Storybook",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-3-2",
                        "t": "Component tokens",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-3-3",
                        "t": "Monorepos",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fe-a-4",
                "t": "System Design for Frontend",
                "time": "2 weeks",
                "d": "Design a scalable e-commerce frontend architecture",
                "res": [
                    [
                        "Frontend System Design",
                        "https://frontendmastery.com/posts/frontend-system-design/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fe-a-4-0",
                        "t": "Caching strategies",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-4-1",
                        "t": "CDN",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fe-a-4-2",
                        "t": "Frontend architecture patterns",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Frontend Developer"
    }
}

BACKEND = {
    "beginner": {
        "career": "Backend Developer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "be-b-0",
                "t": "Python Basics",
                "time": "2 weeks",
                "d": "Write a CLI task manager \u00b7 Build a number guessing game",
                "res": [
                    [
                        "Python.org Tutorial",
                        "https://docs.python.org/3/tutorial/"
                    ],
                    [
                        "Automate the Boring Stuff (free)",
                        "https://automatetheboringstuff.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-b-0-0",
                        "t": "Data types",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-0-1",
                        "t": "Functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-0-2",
                        "t": "OOP",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-0-3",
                        "t": "File I/O",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-b-1",
                "t": "Flask Framework",
                "time": "2 weeks",
                "d": "Build a simple blog REST API",
                "res": [
                    [
                        "Flask Mega-Tutorial",
                        "https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-b-1-0",
                        "t": "Routes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-1-1",
                        "t": "Templates",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-1-2",
                        "t": "Forms",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-1-3",
                        "t": "Flask-SQLAlchemy",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-b-2",
                "t": "SQL & Databases",
                "time": "2 weeks",
                "d": "Design a library management DB \u00b7 Connect Flask to SQLite",
                "res": [
                    [
                        "SQLZoo",
                        "https://sqlzoo.net/"
                    ],
                    [
                        "SQLite Tutorial",
                        "https://www.sqlitetutorial.net/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-b-2-0",
                        "t": "SELECT/INSERT/UPDATE/DELETE",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-2-1",
                        "t": "Joins",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-2-2",
                        "t": "SQLite",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-2-3",
                        "t": "PostgreSQL basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-b-3",
                "t": "REST API Design",
                "time": "1 week",
                "d": "Build a CRUD API for a bookstore",
                "res": [
                    [
                        "REST API Tutorial",
                        "https://restfulapi.net/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-b-3-0",
                        "t": "HTTP methods",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-3-1",
                        "t": "Status codes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-3-2",
                        "t": "JSON",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-3-3",
                        "t": "Postman testing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-b-4",
                "t": "Authentication Basics",
                "time": "1 week",
                "d": "Add login/logout to your Flask app",
                "res": [
                    [
                        "Flask-Login Docs",
                        "https://flask-login.readthedocs.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-b-4-0",
                        "t": "Sessions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-4-1",
                        "t": "Flask-Login",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-b-4-2",
                        "t": "Password hashing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Backend Developer"
    },
    "intermediate": {
        "career": "Backend Developer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "be-i-0",
                "t": "Django Framework",
                "time": "4 weeks",
                "d": "Build a full CRUD app with Django REST Framework",
                "res": [
                    [
                        "Django Docs",
                        "https://docs.djangoproject.com/"
                    ],
                    [
                        "DRF Tutorial",
                        "https://www.django-rest-framework.org/tutorial/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-i-0-0",
                        "t": "Models",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-0-1",
                        "t": "Views",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-0-2",
                        "t": "Templates",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-0-3",
                        "t": "Admin",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-0-4",
                        "t": "DRF",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-i-1",
                "t": "PostgreSQL & ORM",
                "time": "2 weeks",
                "d": "Optimize slow queries with EXPLAIN ANALYZE",
                "res": [
                    [
                        "PostgreSQL Tutorial",
                        "https://www.postgresqltutorial.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-i-1-0",
                        "t": "Advanced queries",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-1-1",
                        "t": "Indexes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-1-2",
                        "t": "Migrations",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-1-3",
                        "t": "SQLAlchemy ORM",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-i-2",
                "t": "JWT & OAuth",
                "time": "1 week",
                "d": "Implement JWT auth in your API",
                "res": [
                    [
                        "JWT.io",
                        "https://jwt.io/introduction/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-i-2-0",
                        "t": "JWT tokens",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-2-1",
                        "t": "Refresh tokens",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-2-2",
                        "t": "OAuth2 flow",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-2-3",
                        "t": "Google login",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-i-3",
                "t": "Caching & Redis",
                "time": "2 weeks",
                "d": "Add Redis caching to your API endpoints",
                "res": [
                    [
                        "Redis University",
                        "https://university.redis.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-i-3-0",
                        "t": "Redis data structures",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-3-1",
                        "t": "Cache-aside pattern",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-3-2",
                        "t": "Rate limiting",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-i-4",
                "t": "Testing & CI",
                "time": "1 week",
                "d": "Write 80% test coverage for your API",
                "res": [
                    [
                        "pytest Docs",
                        "https://docs.pytest.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-i-4-0",
                        "t": "pytest",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-4-1",
                        "t": "Fixtures",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-4-2",
                        "t": "Mocking",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-i-4-3",
                        "t": "GitHub Actions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Backend Developer"
    },
    "advanced": {
        "career": "Backend Developer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "be-a-0",
                "t": "Microservices Architecture",
                "time": "3 weeks",
                "d": "Split a monolith into 3 microservices",
                "res": [
                    [
                        "Microservices.io",
                        "https://microservices.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-a-0-0",
                        "t": "Service decomposition",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-0-1",
                        "t": "API Gateway",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-0-2",
                        "t": "Inter-service communication",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-a-1",
                "t": "Message Queues",
                "time": "2 weeks",
                "d": "Build an async email notification system with Celery",
                "res": [
                    [
                        "Celery Docs",
                        "https://docs.celeryq.dev/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-a-1-0",
                        "t": "RabbitMQ",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-1-1",
                        "t": "Celery",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-1-2",
                        "t": "Kafka basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-1-3",
                        "t": "Async task processing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-a-2",
                "t": "Docker & Kubernetes",
                "time": "3 weeks",
                "d": "Containerize your API and deploy to Kubernetes",
                "res": [
                    [
                        "Play with Docker",
                        "https://labs.play-with-docker.com/"
                    ],
                    [
                        "Kubernetes.io Learn",
                        "https://kubernetes.io/docs/tutorials/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-a-2-0",
                        "t": "Dockerfiles",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-2-1",
                        "t": "Compose",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-2-2",
                        "t": "K8s Pods & Services",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-2-3",
                        "t": "Helm",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-a-3",
                "t": "System Design",
                "time": "4 weeks",
                "d": "Design Twitter / URL shortener from scratch",
                "res": [
                    [
                        "System Design Primer",
                        "https://github.com/donnemartin/system-design-primer"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-a-3-0",
                        "t": "Load balancing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-3-1",
                        "t": "CAP theorem",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-3-2",
                        "t": "Sharding",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-3-3",
                        "t": "Design interviews",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "be-a-4",
                "t": "Observability",
                "time": "1 week",
                "d": "Add structured logging and Prometheus metrics to your API",
                "res": [
                    [
                        "OpenTelemetry Docs",
                        "https://opentelemetry.io/docs/"
                    ]
                ],
                "subs": [
                    {
                        "id": "be-a-4-0",
                        "t": "Logging (structlog)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-4-1",
                        "t": "Metrics (Prometheus)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "be-a-4-2",
                        "t": "Tracing (OpenTelemetry)",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Backend Developer"
    }
}

FULLSTACK = {
    "beginner": {
        "career": "Full Stack Developer",
        "level": "Beginner",
        "duration": "4 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "fs-b-0",
                "t": "HTML, CSS & JavaScript",
                "time": "3 weeks",
                "d": "Build a responsive landing page",
                "res": [
                    [
                        "The Odin Project (free)",
                        "https://www.theodinproject.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-b-0-0",
                        "t": "Semantic HTML",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-0-1",
                        "t": "Flexbox",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-0-2",
                        "t": "JS DOM",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-0-3",
                        "t": "ES6+",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-b-1",
                "t": "Python & Flask",
                "time": "3 weeks",
                "d": "Build a simple blog with Flask",
                "res": [
                    [
                        "Flask Mega-Tutorial",
                        "https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-b-1-0",
                        "t": "Routes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-1-1",
                        "t": "Templates",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-1-2",
                        "t": "Forms",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-1-3",
                        "t": "SQLite",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-b-2",
                "t": "Databases",
                "time": "2 weeks",
                "d": "Build a contact book with a database",
                "res": [
                    [
                        "SQLZoo",
                        "https://sqlzoo.net/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-b-2-0",
                        "t": "SQL basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-2-1",
                        "t": "SQLite",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-2-2",
                        "t": "SQLAlchemy ORM",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-2-3",
                        "t": "CRUD operations",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-b-3",
                "t": "First Full Stack Project",
                "time": "2 weeks",
                "d": "Build a task manager app with login, CRUD, and a styled UI",
                "res": [
                    [
                        "Full Stack Python",
                        "https://www.fullstackpython.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-b-3-0",
                        "t": "Frontend + backend integration",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-3-1",
                        "t": "Forms to DB",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-b-3-2",
                        "t": "User sessions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Full Stack Developer"
    },
    "intermediate": {
        "career": "Full Stack Developer",
        "level": "Intermediate",
        "duration": "5 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "fs-i-0",
                "t": "React.js",
                "time": "4 weeks",
                "d": "Build a React frontend that consumes your Flask API",
                "res": [
                    [
                        "React Official Docs",
                        "https://react.dev/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-i-0-0",
                        "t": "Components",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-0-1",
                        "t": "Hooks",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-0-2",
                        "t": "React Router",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-0-3",
                        "t": "Context API",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-i-1",
                "t": "REST API with Flask/Django",
                "time": "3 weeks",
                "d": "Build a fully authenticated REST API",
                "res": [
                    [
                        "Flask-RESTful Docs",
                        "https://flask-restful.readthedocs.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-i-1-0",
                        "t": "Flask-RESTful",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-1-1",
                        "t": "Serialization",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-1-2",
                        "t": "JWT auth",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-1-3",
                        "t": "CORS",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-i-2",
                "t": "PostgreSQL",
                "time": "2 weeks",
                "d": "Migrate your SQLite app to PostgreSQL",
                "res": [
                    [
                        "PostgreSQL Tutorial",
                        "https://www.postgresqltutorial.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-i-2-0",
                        "t": "Advanced queries",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-2-1",
                        "t": "Indexes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-2-2",
                        "t": "Relationships",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-2-3",
                        "t": "Migrations",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-i-3",
                "t": "Deployment",
                "time": "2 weeks",
                "d": "Deploy your full stack app publicly",
                "res": [
                    [
                        "Railway.app",
                        "https://railway.app/"
                    ],
                    [
                        "Render Docs",
                        "https://render.com/docs"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-i-3-0",
                        "t": "Heroku / Railway",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-3-1",
                        "t": "Render",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-3-2",
                        "t": "Environment variables",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-i-3-3",
                        "t": "Production config",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Full Stack Developer"
    },
    "advanced": {
        "career": "Full Stack Developer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "fs-a-0",
                "t": "Next.js + TypeScript",
                "time": "4 weeks",
                "d": "Build a SaaS app with Next.js App Router",
                "res": [
                    [
                        "Next.js Learn",
                        "https://nextjs.org/learn"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-a-0-0",
                        "t": "App Router",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-0-1",
                        "t": "Server components",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-0-2",
                        "t": "TypeScript",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-0-3",
                        "t": "tRPC",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-a-1",
                "t": "GraphQL",
                "time": "2 weeks",
                "d": "Replace your REST API with GraphQL",
                "res": [
                    [
                        "Apollo GraphQL Tutorial",
                        "https://www.apollographql.com/tutorials/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-a-1-0",
                        "t": "Schema definition",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-1-1",
                        "t": "Resolvers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-1-2",
                        "t": "Apollo Client",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-1-3",
                        "t": "Subscriptions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-a-2",
                "t": "Real-time Features",
                "time": "2 weeks",
                "d": "Build a real-time chat feature",
                "res": [
                    [
                        "Socket.io Docs",
                        "https://socket.io/docs/v4/"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-a-2-0",
                        "t": "WebSockets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-2-1",
                        "t": "Socket.io",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-2-2",
                        "t": "SSE",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-2-3",
                        "t": "Live collaboration",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "fs-a-3",
                "t": "Full Stack Architecture",
                "time": "3 weeks",
                "d": "Design and implement a scalable multi-tenant SaaS",
                "res": [
                    [
                        "Turborepo Docs",
                        "https://turbo.build/repo/docs"
                    ]
                ],
                "subs": [
                    {
                        "id": "fs-a-3-0",
                        "t": "Monorepo setup (Turborepo)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-3-1",
                        "t": "Edge functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-3-2",
                        "t": "Caching layers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "fs-a-3-3",
                        "t": "Scalability",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Full Stack Developer"
    }
}

AI_ML = {
    "beginner": {
        "career": "AI / ML Engineer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "ai-b-0",
                "t": "Python for Data",
                "time": "2 weeks",
                "d": "Analyze a CSV dataset \u00b7 Create 5 types of charts",
                "res": [
                    [
                        "Kaggle Python Course (free)",
                        "https://www.kaggle.com/learn/python"
                    ],
                    [
                        "Kaggle Pandas Course (free)",
                        "https://www.kaggle.com/learn/pandas"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-b-0-0",
                        "t": "NumPy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-0-1",
                        "t": "Pandas",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-0-2",
                        "t": "Matplotlib",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-0-3",
                        "t": "Jupyter Notebooks",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-b-1",
                "t": "Math Foundations",
                "time": "2 weeks",
                "d": "Implement linear regression from scratch using NumPy",
                "res": [
                    [
                        "3Blue1Brown Essence of Linear Algebra",
                        "https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab"
                    ],
                    [
                        "Khan Academy Statistics",
                        "https://www.khanacademy.org/math/statistics-probability"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-b-1-0",
                        "t": "Linear algebra basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-1-1",
                        "t": "Statistics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-1-2",
                        "t": "Probability",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-1-3",
                        "t": "Derivatives",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-b-2",
                "t": "ML with Scikit-learn",
                "time": "3 weeks",
                "d": "Build a spam classifier \u00b7 Predict house prices",
                "res": [
                    [
                        "Scikit-learn Tutorial",
                        "https://scikit-learn.org/stable/tutorial/"
                    ],
                    [
                        "Kaggle Intro to ML (free)",
                        "https://www.kaggle.com/learn/intro-to-machine-learning"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-b-2-0",
                        "t": "Supervised learning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-2-1",
                        "t": "Classification",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-2-2",
                        "t": "Regression",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-2-3",
                        "t": "Model evaluation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-b-3",
                "t": "Data Preprocessing",
                "time": "1 week",
                "d": "Clean a real-world messy dataset from Kaggle",
                "res": [
                    [
                        "Kaggle Data Cleaning (free)",
                        "https://www.kaggle.com/learn/data-cleaning"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-b-3-0",
                        "t": "Missing values",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-3-1",
                        "t": "Encoding",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-3-2",
                        "t": "Scaling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-b-3-3",
                        "t": "Train/test split",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "AI / ML Engineer"
    },
    "intermediate": {
        "career": "AI / ML Engineer",
        "level": "Intermediate",
        "duration": "5 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "ai-i-0",
                "t": "Deep Learning with TensorFlow/Keras",
                "time": "4 weeks",
                "d": "Build an image classifier (CIFAR-10) \u00b7 Recognize handwritten digits",
                "res": [
                    [
                        "TensorFlow Tutorials",
                        "https://www.tensorflow.org/tutorials"
                    ],
                    [
                        "Deep Learning Specialization (audit free)",
                        "https://www.coursera.org/specializations/deep-learning"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-i-0-0",
                        "t": "Neural networks",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-0-1",
                        "t": "CNNs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-0-2",
                        "t": "Activation functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-0-3",
                        "t": "Backpropagation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-i-1",
                "t": "Natural Language Processing",
                "time": "3 weeks",
                "d": "Sentiment analysis on movie reviews \u00b7 Text classification pipeline",
                "res": [
                    [
                        "HuggingFace NLP Course (free)",
                        "https://huggingface.co/learn/nlp-course"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-i-1-0",
                        "t": "Tokenization",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-1-1",
                        "t": "Word embeddings",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-1-2",
                        "t": "RNNs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-1-3",
                        "t": "HuggingFace basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-i-2",
                "t": "PyTorch",
                "time": "3 weeks",
                "d": "Reimplement a Keras model in PyTorch",
                "res": [
                    [
                        "PyTorch Tutorials",
                        "https://pytorch.org/tutorials/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-i-2-0",
                        "t": "Tensors",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-2-1",
                        "t": "Autograd",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-2-2",
                        "t": "Custom datasets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-2-3",
                        "t": "Training loops",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-i-3",
                "t": "Model Evaluation & Tuning",
                "time": "2 weeks",
                "d": "Tune a model with Optuna or GridSearchCV",
                "res": [
                    [
                        "Optuna Docs",
                        "https://optuna.readthedocs.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-i-3-0",
                        "t": "Cross-validation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-3-1",
                        "t": "Hyperparameter tuning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-3-2",
                        "t": "Confusion matrix",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-3-3",
                        "t": "ROC-AUC",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-i-4",
                "t": "ML Project End-to-End",
                "time": "2 weeks",
                "d": "Complete a Kaggle competition end-to-end",
                "res": [
                    [
                        "Kaggle Competitions",
                        "https://www.kaggle.com/competitions"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-i-4-0",
                        "t": "Problem framing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-4-1",
                        "t": "EDA",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-4-2",
                        "t": "Feature engineering",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-i-4-3",
                        "t": "Deployment basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "AI / ML Engineer"
    },
    "advanced": {
        "career": "AI / ML Engineer",
        "level": "Advanced",
        "duration": "6 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "ai-a-0",
                "t": "Transformers & LLMs",
                "time": "4 weeks",
                "d": "Fine-tune a HuggingFace model on a custom dataset",
                "res": [
                    [
                        "HuggingFace Transformers",
                        "https://huggingface.co/docs/transformers"
                    ],
                    [
                        "Andrej Karpathy - Build GPT",
                        "https://www.youtube.com/watch?v=kCc8FmEb1nY"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-a-0-0",
                        "t": "Attention mechanism",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-0-1",
                        "t": "BERT/GPT architecture",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-0-2",
                        "t": "Fine-tuning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-0-3",
                        "t": "PEFT/LoRA",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-a-1",
                "t": "MLOps",
                "time": "3 weeks",
                "d": "Track experiments with MLflow \u00b7 Version datasets with DVC",
                "res": [
                    [
                        "MLflow Docs",
                        "https://mlflow.org/docs/latest/index.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-a-1-0",
                        "t": "MLflow",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-1-1",
                        "t": "DVC",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-1-2",
                        "t": "Model versioning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-1-3",
                        "t": "CI/CD for ML",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-a-2",
                "t": "Model Deployment",
                "time": "3 weeks",
                "d": "Deploy a model as a REST API with FastAPI",
                "res": [
                    [
                        "FastAPI Docs",
                        "https://fastapi.tiangolo.com/"
                    ],
                    [
                        "Gradio Docs",
                        "https://www.gradio.app/docs/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-a-2-0",
                        "t": "FastAPI serving",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-2-1",
                        "t": "ONNX",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-2-2",
                        "t": "TorchServe",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-2-3",
                        "t": "Gradio / Streamlit",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-a-3",
                "t": "Reinforcement Learning",
                "time": "3 weeks",
                "d": "Train an agent to play CartPole",
                "res": [
                    [
                        "Spinning Up in RL (OpenAI)",
                        "https://spinningup.openai.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-a-3-0",
                        "t": "MDPs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-3-1",
                        "t": "Q-learning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-3-2",
                        "t": "Policy gradient",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-3-3",
                        "t": "OpenAI Gym",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ai-a-4",
                "t": "AI Research & Paper Reading",
                "time": "3 weeks",
                "d": "Reproduce one arxiv paper result \u00b7 Write a short research report",
                "res": [
                    [
                        "Papers With Code",
                        "https://paperswithcode.com/"
                    ],
                    [
                        "Arxiv CS.LG",
                        "https://arxiv.org/list/cs.LG/recent"
                    ]
                ],
                "subs": [
                    {
                        "id": "ai-a-4-0",
                        "t": "Reading arxiv papers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-4-1",
                        "t": "Reproducing results",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ai-a-4-2",
                        "t": "Writing reports",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "AI / ML Engineer"
    }
}

DATA_SCIENTIST = {
    "beginner": {
        "career": "Data Scientist",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "ds-b-0",
                "t": "Python & Data Tools",
                "time": "2 weeks",
                "d": "Load and explore a real dataset \u00b7 Calculate summary statistics",
                "res": [
                    [
                        "Kaggle Python (free)",
                        "https://www.kaggle.com/learn/python"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-b-0-0",
                        "t": "Python basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-0-1",
                        "t": "Pandas",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-0-2",
                        "t": "NumPy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-0-3",
                        "t": "Jupyter",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-b-1",
                "t": "Exploratory Data Analysis",
                "time": "2 weeks",
                "d": "Perform full EDA on the Titanic dataset",
                "res": [
                    [
                        "Kaggle EDA Guide",
                        "https://www.kaggle.com/learn/data-visualization"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-b-1-0",
                        "t": "Distributions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-1-1",
                        "t": "Correlation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-1-2",
                        "t": "Seaborn / Matplotlib",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-1-3",
                        "t": "Outliers",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-b-2",
                "t": "Statistics for Data Science",
                "time": "2 weeks",
                "d": "Run an A/B test simulation \u00b7 Test a hypothesis on a dataset",
                "res": [
                    [
                        "StatQuest YouTube",
                        "https://www.youtube.com/c/joshstarmer"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-b-2-0",
                        "t": "Hypothesis testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-2-1",
                        "t": "p-values",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-2-2",
                        "t": "Confidence intervals",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-2-3",
                        "t": "Distributions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-b-3",
                "t": "Intro to Machine Learning",
                "time": "2 weeks",
                "d": "Predict sales using linear regression",
                "res": [
                    [
                        "Kaggle Intro to ML (free)",
                        "https://www.kaggle.com/learn/intro-to-machine-learning"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-b-3-0",
                        "t": "Regression",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-3-1",
                        "t": "Classification",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-3-2",
                        "t": "Decision trees",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-b-3-3",
                        "t": "Model metrics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Data Scientist"
    },
    "intermediate": {
        "career": "Data Scientist",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "ds-i-0",
                "t": "Feature Engineering",
                "time": "2 weeks",
                "d": "Engineer features to improve model score by 5%",
                "res": [
                    [
                        "Kaggle Feature Engineering (free)",
                        "https://www.kaggle.com/learn/feature-engineering"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-i-0-0",
                        "t": "Encoding",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-0-1",
                        "t": "Scaling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-0-2",
                        "t": "Interaction features",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-0-3",
                        "t": "Dimensionality reduction (PCA)",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-i-1",
                "t": "Advanced ML Algorithms",
                "time": "3 weeks",
                "d": "Win a Kaggle tabular competition using XGBoost",
                "res": [
                    [
                        "XGBoost Docs",
                        "https://xgboost.readthedocs.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-i-1-0",
                        "t": "XGBoost",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-1-1",
                        "t": "LightGBM",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-1-2",
                        "t": "Random Forests",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-1-3",
                        "t": "Stacking & ensembles",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-i-2",
                "t": "SQL for Data Science",
                "time": "2 weeks",
                "d": "Answer 10 business questions using SQL alone",
                "res": [
                    [
                        "Mode SQL Tutorial",
                        "https://mode.com/sql-tutorial/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-i-2-0",
                        "t": "Window functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-2-1",
                        "t": "CTEs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-2-2",
                        "t": "Aggregations",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-2-3",
                        "t": "BigQuery basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-i-3",
                "t": "Data Storytelling",
                "time": "2 weeks",
                "d": "Build a 3-page dashboard in Tableau Public",
                "res": [
                    [
                        "Tableau Public",
                        "https://public.tableau.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-i-3-0",
                        "t": "Tableau / Power BI",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-3-1",
                        "t": "Storytelling with charts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-3-2",
                        "t": "Executive dashboards",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-i-4",
                "t": "End-to-End Project",
                "time": "3 weeks",
                "d": "Deliver a full data science project with slides and code",
                "res": [
                    [
                        "Kaggle Datasets",
                        "https://www.kaggle.com/datasets"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-i-4-0",
                        "t": "Problem definition",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-4-1",
                        "t": "Data collection",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-4-2",
                        "t": "Modeling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-i-4-3",
                        "t": "Presentation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Data Scientist"
    },
    "advanced": {
        "career": "Data Scientist",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "ds-a-0",
                "t": "Bayesian Statistics",
                "time": "3 weeks",
                "d": "Build a Bayesian A/B test model",
                "res": [
                    [
                        "Probabilistic Programming & Bayesian Methods",
                        "https://github.com/CamDavidsonPilon/Probabilistic-Programming-and-Bayesian-Methods-for-Hackers"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-a-0-0",
                        "t": "Bayes theorem",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-0-1",
                        "t": "MCMC",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-0-2",
                        "t": "PyMC",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-0-3",
                        "t": "Posterior distributions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-a-1",
                "t": "Time Series Analysis",
                "time": "3 weeks",
                "d": "Forecast monthly sales for 12 months",
                "res": [
                    [
                        "Facebook Prophet Docs",
                        "https://facebook.github.io/prophet/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-a-1-0",
                        "t": "ARIMA",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-1-1",
                        "t": "Prophet",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-1-2",
                        "t": "Seasonal decomposition",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-1-3",
                        "t": "Forecasting",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-a-2",
                "t": "Deep Learning for Tabular & NLP",
                "time": "3 weeks",
                "d": "Apply NLP features to a tabular classification problem",
                "res": [
                    [
                        "fast.ai Course",
                        "https://course.fast.ai/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-a-2-0",
                        "t": "TabNet",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-2-1",
                        "t": "Text classification",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-2-2",
                        "t": "Embeddings for features",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-a-3",
                "t": "Data Engineering Basics",
                "time": "2 weeks",
                "d": "Build a simple ETL pipeline with Airflow",
                "res": [
                    [
                        "Apache Airflow Docs",
                        "https://airflow.apache.org/docs/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-a-3-0",
                        "t": "ETL pipelines",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-3-1",
                        "t": "Airflow",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-3-2",
                        "t": "Data lakes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-3-3",
                        "t": "Spark intro",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ds-a-4",
                "t": "Causal Inference",
                "time": "2 weeks",
                "d": "Estimate causal effect of a marketing campaign",
                "res": [
                    [
                        "DoWhy Docs",
                        "https://py-why.github.io/dowhy/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ds-a-4-0",
                        "t": "RCTs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-4-1",
                        "t": "Difference-in-differences",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-4-2",
                        "t": "DoWhy library",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ds-a-4-3",
                        "t": "CATE",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Data Scientist"
    }
}

CYBER_SECURITY = {
    "beginner": {
        "career": "Cyber Security Engineer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "cy-b-0",
                "t": "Networking Fundamentals",
                "time": "2 weeks",
                "d": "Use Wireshark to capture & analyze packets",
                "res": [
                    [
                        "Professor Messer CompTIA Network+",
                        "https://www.professormesser.com/network-plus/n10-008/n10-008-video/n10-008-training-course/"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-b-0-0",
                        "t": "OSI model",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-0-1",
                        "t": "TCP/IP",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-0-2",
                        "t": "DNS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-0-3",
                        "t": "HTTP/HTTPS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-0-4",
                        "t": "Firewalls",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-b-1",
                "t": "Linux Basics",
                "time": "2 weeks",
                "d": "Complete OverTheWire Bandit (levels 0-15)",
                "res": [
                    [
                        "OverTheWire Bandit",
                        "https://overthewire.org/wargames/bandit/"
                    ],
                    [
                        "Linux Journey",
                        "https://linuxjourney.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-b-1-0",
                        "t": "File system",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-1-1",
                        "t": "Permissions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-1-2",
                        "t": "Bash scripting",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-1-3",
                        "t": "Process management",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-b-2",
                "t": "Security Fundamentals",
                "time": "2 weeks",
                "d": "Study and summarize the OWASP Top 10",
                "res": [
                    [
                        "OWASP Top 10",
                        "https://owasp.org/www-project-top-ten/"
                    ],
                    [
                        "TryHackMe (free rooms)",
                        "https://tryhackme.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-b-2-0",
                        "t": "CIA triad",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-2-1",
                        "t": "Cryptography basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-2-2",
                        "t": "Common vulnerabilities (OWASP Top 10)",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-b-3",
                "t": "Intro to Ethical Hacking",
                "time": "2 weeks",
                "d": "Complete TryHackMe 'Pre-Security' learning path",
                "res": [
                    [
                        "TryHackMe Pre-Security",
                        "https://tryhackme.com/path/outline/presecurity"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-b-3-0",
                        "t": "Kali Linux setup",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-3-1",
                        "t": "Nmap scanning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-b-3-2",
                        "t": "Basic exploitation concepts",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Cyber Security Engineer"
    },
    "intermediate": {
        "career": "Cyber Security Engineer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "cy-i-0",
                "t": "Web Application Security",
                "time": "3 weeks",
                "d": "Complete DVWA (Damn Vulnerable Web App) all modules",
                "res": [
                    [
                        "PortSwigger Web Security Academy (free)",
                        "https://portswigger.net/web-security"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-i-0-0",
                        "t": "SQL injection",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-0-1",
                        "t": "XSS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-0-2",
                        "t": "CSRF",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-0-3",
                        "t": "Burp Suite",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-i-1",
                "t": "Network Penetration Testing",
                "time": "3 weeks",
                "d": "Hack a Hack The Box starter machine",
                "res": [
                    [
                        "Hack The Box",
                        "https://www.hackthebox.com/"
                    ],
                    [
                        "TryHackMe Jr Penetration Tester",
                        "https://tryhackme.com/path/outline/jrpenetrationtester"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-i-1-0",
                        "t": "Metasploit",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-1-1",
                        "t": "Vulnerability scanning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-1-2",
                        "t": "Exploitation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-1-3",
                        "t": "Post-exploitation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-i-2",
                "t": "Cryptography & PKI",
                "time": "2 weeks",
                "d": "Implement AES encryption in Python",
                "res": [
                    [
                        "Cryptohack (free)",
                        "https://cryptohack.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-i-2-0",
                        "t": "Symmetric/asymmetric encryption",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-2-1",
                        "t": "TLS/SSL",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-2-2",
                        "t": "Certificates",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-2-3",
                        "t": "Hashing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-i-3",
                "t": "SIEM & Log Analysis",
                "time": "2 weeks",
                "d": "Analyze a PCAP file for indicators of compromise",
                "res": [
                    [
                        "Splunk Free Training",
                        "https://www.splunk.com/en_us/training/free-courses/splunk-fundamentals-1.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-i-3-0",
                        "t": "Splunk basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-3-1",
                        "t": "Log formats",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-3-2",
                        "t": "Threat detection rules",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-i-3-3",
                        "t": "Incident response",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Cyber Security Engineer"
    },
    "advanced": {
        "career": "Cyber Security Engineer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "cy-a-0",
                "t": "Red Team Operations",
                "time": "4 weeks",
                "d": "Complete a full TryHackMe Red Team path",
                "res": [
                    [
                        "TryHackMe Red Teaming",
                        "https://tryhackme.com/path/outline/redteaming"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-a-0-0",
                        "t": "Advanced exploitation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-0-1",
                        "t": "C2 frameworks (Cobalt Strike concepts)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-0-2",
                        "t": "Pivoting",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-0-3",
                        "t": "Evasion",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-a-1",
                "t": "Malware Analysis",
                "time": "3 weeks",
                "d": "Analyze a real malware sample in a sandbox",
                "res": [
                    [
                        "ANY.RUN Sandbox",
                        "https://app.any.run/"
                    ],
                    [
                        "Malware Unicorn Workshops",
                        "https://malwareunicorn.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-a-1-0",
                        "t": "Static analysis",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-1-1",
                        "t": "Dynamic analysis",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-1-2",
                        "t": "IDA Pro basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-1-3",
                        "t": "Sandboxing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-a-2",
                "t": "Cloud Security",
                "time": "3 weeks",
                "d": "Find vulnerabilities in a CloudGoat environment",
                "res": [
                    [
                        "CloudGoat by Rhino Security",
                        "https://github.com/RhinoSecurityLabs/cloudgoat"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-a-2-0",
                        "t": "AWS IAM",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-2-1",
                        "t": "S3 misconfigurations",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-2-2",
                        "t": "Cloud attack paths",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-2-3",
                        "t": "Prowler",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "cy-a-3",
                "t": "Security Research & CVEs",
                "time": "4 weeks",
                "d": "Submit a valid bug bounty report on HackerOne",
                "res": [
                    [
                        "HackerOne",
                        "https://www.hackerone.com/"
                    ],
                    [
                        "Bugcrowd",
                        "https://www.bugcrowd.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "cy-a-3-0",
                        "t": "Vulnerability research",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-3-1",
                        "t": "0-day disclosure",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "cy-a-3-2",
                        "t": "Bug bounty programs",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Cyber Security Engineer"
    }
}

DEVOPS = {
    "beginner": {
        "career": "DevOps Engineer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "do-b-0",
                "t": "Linux & Bash",
                "time": "2 weeks",
                "d": "Write a bash script to automate backups",
                "res": [
                    [
                        "Linux Command Line Book (free)",
                        "https://linuxcommand.org/tlcl.php"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-b-0-0",
                        "t": "Shell commands",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-0-1",
                        "t": "Bash scripting",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-0-2",
                        "t": "Cron jobs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-0-3",
                        "t": "SSH",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-b-1",
                "t": "Git & Version Control",
                "time": "1 week",
                "d": "Implement GitFlow on a sample project",
                "res": [
                    [
                        "Atlassian Git Tutorials",
                        "https://www.atlassian.com/git/tutorials"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-b-1-0",
                        "t": "Branching strategies",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-1-1",
                        "t": "Pull requests",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-1-2",
                        "t": "Merge conflicts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-1-3",
                        "t": "Git hooks",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-b-2",
                "t": "Docker Basics",
                "time": "3 weeks",
                "d": "Dockerize a Flask app with Compose (app + DB)",
                "res": [
                    [
                        "Play with Docker",
                        "https://labs.play-with-docker.com/"
                    ],
                    [
                        "Docker Docs Get Started",
                        "https://docs.docker.com/get-started/"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-b-2-0",
                        "t": "Images & containers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-2-1",
                        "t": "Dockerfile",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-2-2",
                        "t": "Docker Compose",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-2-3",
                        "t": "Volumes & networking",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-b-3",
                "t": "CI/CD Basics",
                "time": "2 weeks",
                "d": "Set up a CI pipeline that runs tests on every push",
                "res": [
                    [
                        "GitHub Actions Docs",
                        "https://docs.github.com/en/actions"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-b-3-0",
                        "t": "GitHub Actions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-3-1",
                        "t": "Pipelines",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-3-2",
                        "t": "Build & test automation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-b-3-3",
                        "t": "Artifacts",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "DevOps Engineer"
    },
    "intermediate": {
        "career": "DevOps Engineer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "do-i-0",
                "t": "Kubernetes",
                "time": "4 weeks",
                "d": "Deploy a multi-container app on Minikube",
                "res": [
                    [
                        "Kubernetes.io Interactive Tutorial",
                        "https://kubernetes.io/docs/tutorials/kubernetes-basics/"
                    ],
                    [
                        "KodeKloud (free tier)",
                        "https://kodekloud.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-i-0-0",
                        "t": "Pods",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-0-1",
                        "t": "Deployments",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-0-2",
                        "t": "Services",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-0-3",
                        "t": "ConfigMaps",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-0-4",
                        "t": "Ingress",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-i-1",
                "t": "Infrastructure as Code",
                "time": "3 weeks",
                "d": "Provision an EC2 instance with Terraform",
                "res": [
                    [
                        "Terraform Learn",
                        "https://developer.hashicorp.com/terraform/tutorials"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-i-1-0",
                        "t": "Terraform basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-1-1",
                        "t": "Ansible",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-1-2",
                        "t": "Modules",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-1-3",
                        "t": "State management",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-i-2",
                "t": "Monitoring & Alerting",
                "time": "2 weeks",
                "d": "Set up a Prometheus + Grafana stack for your app",
                "res": [
                    [
                        "Grafana Labs Tutorials",
                        "https://grafana.com/tutorials/"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-i-2-0",
                        "t": "Prometheus",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-2-1",
                        "t": "Grafana",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-2-2",
                        "t": "Alertmanager",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-2-3",
                        "t": "Dashboards",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-i-3",
                "t": "Cloud Platforms (AWS/GCP)",
                "time": "3 weeks",
                "d": "Deploy a containerized app to AWS ECS",
                "res": [
                    [
                        "AWS Free Tier",
                        "https://aws.amazon.com/free/"
                    ],
                    [
                        "AWS Skill Builder",
                        "https://skillbuilder.aws/"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-i-3-0",
                        "t": "EC2",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-3-1",
                        "t": "S3",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-3-2",
                        "t": "VPC",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-3-3",
                        "t": "IAM",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-i-3-4",
                        "t": "Lambda basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "DevOps Engineer"
    },
    "advanced": {
        "career": "DevOps Engineer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "do-a-0",
                "t": "GitOps & ArgoCD",
                "time": "2 weeks",
                "d": "Implement full GitOps workflow with ArgoCD",
                "res": [
                    [
                        "ArgoCD Docs",
                        "https://argo-cd.readthedocs.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-a-0-0",
                        "t": "GitOps principles",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-0-1",
                        "t": "ArgoCD setup",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-0-2",
                        "t": "Flux",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-0-3",
                        "t": "Automated sync",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-a-1",
                "t": "Service Mesh",
                "time": "2 weeks",
                "d": "Deploy Istio on a Kubernetes cluster",
                "res": [
                    [
                        "Istio Docs",
                        "https://istio.io/latest/docs/"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-a-1-0",
                        "t": "Istio / Linkerd",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-1-1",
                        "t": "mTLS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-1-2",
                        "t": "Traffic management",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-1-3",
                        "t": "Observability",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-a-2",
                "t": "Security in DevOps (DevSecOps)",
                "time": "3 weeks",
                "d": "Add Trivy scanning to your CI pipeline",
                "res": [
                    [
                        "HashiCorp Vault",
                        "https://developer.hashicorp.com/vault/tutorials"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-a-2-0",
                        "t": "SAST/DAST",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-2-1",
                        "t": "Container scanning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-2-2",
                        "t": "Secrets management (Vault)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-2-3",
                        "t": "SBOM",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "do-a-3",
                "t": "SRE Practices",
                "time": "3 weeks",
                "d": "Run a chaos experiment with LitmusChaos",
                "res": [
                    [
                        "Google SRE Book (free)",
                        "https://sre.google/sre-book/table-of-contents/"
                    ]
                ],
                "subs": [
                    {
                        "id": "do-a-3-0",
                        "t": "SLOs/SLAs/SLIs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-3-1",
                        "t": "Error budgets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-3-2",
                        "t": "Chaos engineering",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "do-a-3-3",
                        "t": "Incident management",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "DevOps Engineer"
    }
}

MOBILE = {
    "beginner": {
        "career": "Mobile Developer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "mob-b-0",
                "t": "Flutter & Dart Basics",
                "time": "3 weeks",
                "d": "Build a counter app \u00b7 Build a BMI calculator",
                "res": [
                    [
                        "Flutter.dev Learn",
                        "https://flutter.dev/learn"
                    ],
                    [
                        "Dart.dev Tour",
                        "https://dart.dev/language"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-b-0-0",
                        "t": "Dart syntax",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-0-1",
                        "t": "Widgets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-0-2",
                        "t": "Layouts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-0-3",
                        "t": "Hot reload",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-b-1",
                "t": "Navigation & State",
                "time": "2 weeks",
                "d": "Build a multi-screen quiz app",
                "res": [
                    [
                        "Flutter Navigation",
                        "https://docs.flutter.dev/development/ui/navigation"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-b-1-0",
                        "t": "Navigator 2.0",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-1-1",
                        "t": "Provider",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-1-2",
                        "t": "setState",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-1-3",
                        "t": "GetX basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-b-2",
                "t": "UI Components",
                "time": "2 weeks",
                "d": "Clone a popular app's UI (Spotify / Airbnb)",
                "res": [
                    [
                        "Flutter Widget Catalog",
                        "https://docs.flutter.dev/development/ui/widgets"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-b-2-0",
                        "t": "Material Design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-2-1",
                        "t": "Custom widgets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-2-2",
                        "t": "Animations",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-2-3",
                        "t": "Responsive layouts",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-b-3",
                "t": "First App on Device",
                "time": "1 week",
                "d": "Run your quiz app on a real device or emulator",
                "res": [
                    [
                        "Flutter Install Guide",
                        "https://docs.flutter.dev/get-started/install"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-b-3-0",
                        "t": "Android emulator",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-3-1",
                        "t": "iOS Simulator",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-3-2",
                        "t": "Build & run",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-b-3-3",
                        "t": "App icons & splash",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Mobile Developer"
    },
    "intermediate": {
        "career": "Mobile Developer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "mob-i-0",
                "t": "Firebase Integration",
                "time": "3 weeks",
                "d": "Build a real-time chat app with Firebase",
                "res": [
                    [
                        "FlutterFire Docs",
                        "https://firebase.flutter.dev/docs/overview/"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-i-0-0",
                        "t": "Authentication",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-0-1",
                        "t": "Firestore",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-0-2",
                        "t": "Storage",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-0-3",
                        "t": "Cloud Functions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-i-1",
                "t": "REST API & Local Storage",
                "time": "2 weeks",
                "d": "Build a news app that caches articles offline",
                "res": [
                    [
                        "pub.dev packages",
                        "https://pub.dev/"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-i-1-0",
                        "t": "http package",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-1-1",
                        "t": "JSON parsing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-1-2",
                        "t": "SharedPreferences",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-1-3",
                        "t": "SQLite (sqflite)",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-i-2",
                "t": "Riverpod / Bloc",
                "time": "3 weeks",
                "d": "Refactor your chat app to use Riverpod",
                "res": [
                    [
                        "Riverpod Docs",
                        "https://riverpod.dev/"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-i-2-0",
                        "t": "State management patterns",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-2-1",
                        "t": "Riverpod providers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-2-2",
                        "t": "BLoC pattern",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-i-3",
                "t": "Publish to Stores",
                "time": "1 week",
                "d": "Publish your app to Google Play (free)",
                "res": [
                    [
                        "Flutter Deployment Guide",
                        "https://docs.flutter.dev/deployment/android"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-i-3-0",
                        "t": "Google Play Console",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-3-1",
                        "t": "App Store Connect",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-i-3-2",
                        "t": "Signing & versioning",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Mobile Developer"
    },
    "advanced": {
        "career": "Mobile Developer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "mob-a-0",
                "t": "Native Integration",
                "time": "2 weeks",
                "d": "Build a Flutter plugin that uses a native camera API",
                "res": [
                    [
                        "Flutter Platform Channels",
                        "https://docs.flutter.dev/development/platform-integration/platform-channels"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-a-0-0",
                        "t": "Platform channels",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-0-1",
                        "t": "Method channels",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-0-2",
                        "t": "Native Kotlin/Swift modules",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-a-1",
                "t": "Performance & Profiling",
                "time": "2 weeks",
                "d": "Profile your app and reduce frame drops to 0",
                "res": [
                    [
                        "Flutter Performance Docs",
                        "https://docs.flutter.dev/perf"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-a-1-0",
                        "t": "Flutter DevTools",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-1-1",
                        "t": "Frame budget",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-1-2",
                        "t": "Jank reduction",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-1-3",
                        "t": "Image caching",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-a-2",
                "t": "On-device ML",
                "time": "3 weeks",
                "d": "Add real-time object detection to your app",
                "res": [
                    [
                        "TFLite Flutter",
                        "https://pub.dev/packages/tflite_flutter"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-a-2-0",
                        "t": "TensorFlow Lite",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-2-1",
                        "t": "ML Kit",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-2-2",
                        "t": "On-device inference",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-2-3",
                        "t": "Model conversion",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "mob-a-3",
                "t": "Monetization & Analytics",
                "time": "2 weeks",
                "d": "Implement in-app purchases in a test app",
                "res": [
                    [
                        "in_app_purchase package",
                        "https://pub.dev/packages/in_app_purchase"
                    ]
                ],
                "subs": [
                    {
                        "id": "mob-a-3-0",
                        "t": "In-app purchases",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-3-1",
                        "t": "AdMob",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-3-2",
                        "t": "Firebase Analytics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "mob-a-3-3",
                        "t": "A/B testing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Mobile Developer"
    }
}

BLOCKCHAIN = {
    "beginner": {
        "career": "Blockchain Developer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "bc-b-0",
                "t": "Blockchain Fundamentals",
                "time": "1 week",
                "d": "Create a MetaMask wallet \u00b7 Make a testnet transaction",
                "res": [
                    [
                        "Ethereum.org Learn",
                        "https://ethereum.org/en/learn/"
                    ],
                    [
                        "CryptoZombies (free)",
                        "https://cryptozombies.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-b-0-0",
                        "t": "What is blockchain",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-0-1",
                        "t": "Consensus mechanisms",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-0-2",
                        "t": "Wallets & keys",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-0-3",
                        "t": "Bitcoin vs Ethereum",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-b-1",
                "t": "Solidity Basics",
                "time": "4 weeks",
                "d": "Write a simple storage contract \u00b7 Create an ERC-20 token",
                "res": [
                    [
                        "Solidity Docs",
                        "https://docs.soliditylang.org/"
                    ],
                    [
                        "CryptoZombies",
                        "https://cryptozombies.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-b-1-0",
                        "t": "Data types",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-1-1",
                        "t": "Functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-1-2",
                        "t": "Modifiers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-1-3",
                        "t": "Events",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-1-4",
                        "t": "Mappings",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-b-2",
                "t": "Hardhat Development",
                "time": "2 weeks",
                "d": "Deploy your ERC-20 token to Sepolia testnet",
                "res": [
                    [
                        "Hardhat Docs",
                        "https://hardhat.org/docs"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-b-2-0",
                        "t": "Hardhat setup",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-2-1",
                        "t": "Compile & deploy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-2-2",
                        "t": "Local blockchain",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-2-3",
                        "t": "Test scripts",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-b-3",
                "t": "Web3.js / Ethers.js",
                "time": "1 week",
                "d": "Build a simple dApp frontend that reads your contract",
                "res": [
                    [
                        "Ethers.js Docs",
                        "https://docs.ethers.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-b-3-0",
                        "t": "Connect wallet",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-3-1",
                        "t": "Read contract data",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-b-3-2",
                        "t": "Send transactions",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Blockchain Developer"
    },
    "intermediate": {
        "career": "Blockchain Developer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "bc-i-0",
                "t": "Smart Contract Patterns",
                "time": "3 weeks",
                "d": "Build an upgradeable ERC-721 NFT contract",
                "res": [
                    [
                        "OpenZeppelin Docs",
                        "https://docs.openzeppelin.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-i-0-0",
                        "t": "OpenZeppelin",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-0-1",
                        "t": "Proxy patterns",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-0-2",
                        "t": "Upgradeable contracts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-0-3",
                        "t": "Access control",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-i-1",
                "t": "DeFi Protocols",
                "time": "3 weeks",
                "d": "Fork Uniswap V2 and deploy a local DEX",
                "res": [
                    [
                        "Uniswap V2 Docs",
                        "https://docs.uniswap.org/contracts/v2/overview"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-i-1-0",
                        "t": "AMMs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-1-1",
                        "t": "Liquidity pools",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-1-2",
                        "t": "Lending protocols",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-1-3",
                        "t": "Flash loans",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-i-2",
                "t": "Smart Contract Security",
                "time": "2 weeks",
                "d": "Complete Ethernaut security challenges",
                "res": [
                    [
                        "Ethernaut",
                        "https://ethernaut.openzeppelin.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-i-2-0",
                        "t": "Reentrancy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-2-1",
                        "t": "Integer overflow",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-2-2",
                        "t": "Access control bugs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-2-3",
                        "t": "Slither / MythX",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-i-3",
                "t": "Full dApp",
                "time": "3 weeks",
                "d": "Build and deploy a full NFT marketplace dApp",
                "res": [
                    [
                        "Wagmi Docs",
                        "https://wagmi.sh/"
                    ],
                    [
                        "The Graph Docs",
                        "https://thegraph.com/docs/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-i-3-0",
                        "t": "React + Wagmi",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-3-1",
                        "t": "IPFS for storage",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-3-2",
                        "t": "The Graph (indexing)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-i-3-3",
                        "t": "Deployment",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Blockchain Developer"
    },
    "advanced": {
        "career": "Blockchain Developer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "bc-a-0",
                "t": "Layer 2 & Scaling",
                "time": "3 weeks",
                "d": "Deploy a contract on Arbitrum Sepolia",
                "res": [
                    [
                        "L2BEAT",
                        "https://l2beat.com/"
                    ],
                    [
                        "Arbitrum Docs",
                        "https://docs.arbitrum.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-a-0-0",
                        "t": "Optimistic rollups",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-0-1",
                        "t": "ZK-rollups",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-0-2",
                        "t": "Arbitrum",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-0-3",
                        "t": "Polygon zkEVM",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-a-1",
                "t": "Zero-Knowledge Proofs",
                "time": "4 weeks",
                "d": "Build a ZK proof that verifies age without revealing it",
                "res": [
                    [
                        "ZKP Learning Resources",
                        "https://zkproof.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-a-1-0",
                        "t": "ZK basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-1-1",
                        "t": "Circom / snarkjs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-1-2",
                        "t": "Groth16",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-1-3",
                        "t": "ZK applications",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-a-2",
                "t": "Protocol Design",
                "time": "4 weeks",
                "d": "Design a governance DAO with voting and treasury",
                "res": [
                    [
                        "Compound Governance Docs",
                        "https://compound.finance/governance"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-a-2-0",
                        "t": "Tokenomics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-2-1",
                        "t": "Governance",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-2-2",
                        "t": "DAO structures",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-2-3",
                        "t": "Incentive design",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "bc-a-3",
                "t": "Audit & Bug Bounty",
                "time": "3 weeks",
                "d": "Participate in a Code4rena or Sherlock audit",
                "res": [
                    [
                        "Code4rena",
                        "https://code4rena.com/"
                    ],
                    [
                        "Foundry Docs",
                        "https://book.getfoundry.sh/"
                    ]
                ],
                "subs": [
                    {
                        "id": "bc-a-3-0",
                        "t": "Manual audit methodology",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-3-1",
                        "t": "Foundry fuzzing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "bc-a-3-2",
                        "t": "Code4rena contests",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Blockchain Developer"
    }
}

GAME_DEV = {
    "beginner": {
        "career": "Game Developer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "ga-b-0",
                "t": "Godot Engine Basics",
                "time": "2 weeks",
                "d": "Build Pong \u00b7 Build a simple platformer",
                "res": [
                    [
                        "Godot Docs",
                        "https://docs.godotengine.org/"
                    ],
                    [
                        "GDQuest Godot Tutorials",
                        "https://www.gdquest.com/tutorial/godot/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-b-0-0",
                        "t": "Scenes & nodes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-0-1",
                        "t": "GDScript",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-0-2",
                        "t": "2D sprites",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-0-3",
                        "t": "Input handling",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-b-1",
                "t": "Game Physics & Collision",
                "time": "2 weeks",
                "d": "Add gravity and collision to your platformer",
                "res": [
                    [
                        "Godot Physics Tutorial",
                        "https://docs.godotengine.org/en/stable/tutorials/physics/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-b-1-0",
                        "t": "RigidBody2D",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-1-1",
                        "t": "KinematicBody",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-1-2",
                        "t": "CollisionShape",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-1-3",
                        "t": "Areas",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-b-2",
                "t": "Tilemaps & Level Design",
                "time": "2 weeks",
                "d": "Design 3 levels for your platformer",
                "res": [
                    [
                        "Godot TileMap Docs",
                        "https://docs.godotengine.org/en/stable/tutorials/2d/using_tilemaps.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-b-2-0",
                        "t": "TileMap node",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-2-1",
                        "t": "Autotile",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-2-2",
                        "t": "Level scenes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-2-3",
                        "t": "Camera2D",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-b-3",
                "t": "Audio & Polish",
                "time": "1 week",
                "d": "Add sound effects, music, and particle effects",
                "res": [
                    [
                        "Freesound.org (free audio)",
                        "https://freesound.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-b-3-0",
                        "t": "AudioStreamPlayer",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-3-1",
                        "t": "SFX",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-3-2",
                        "t": "Music loops",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-3-3",
                        "t": "Particles",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-b-4",
                "t": "Export & Publish",
                "time": "1 week",
                "d": "Publish your game to itch.io",
                "res": [
                    [
                        "itch.io",
                        "https://itch.io/"
                    ],
                    [
                        "Godot Export Docs",
                        "https://docs.godotengine.org/en/stable/tutorials/export/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-b-4-0",
                        "t": "Export templates",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-4-1",
                        "t": "Web export (HTML5)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-b-4-2",
                        "t": "itch.io publishing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Game Developer"
    },
    "intermediate": {
        "career": "Game Developer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "ga-i-0",
                "t": "3D Game Development",
                "time": "4 weeks",
                "d": "Build a basic 3D FPS prototype",
                "res": [
                    [
                        "Godot 3D Tutorial",
                        "https://docs.godotengine.org/en/stable/tutorials/3d/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-i-0-0",
                        "t": "3D scenes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-0-1",
                        "t": "MeshInstance3D",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-0-2",
                        "t": "CharacterBody3D",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-0-3",
                        "t": "3D camera",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-0-4",
                        "t": "Lighting",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-i-1",
                "t": "Game AI",
                "time": "2 weeks",
                "d": "Add a patrolling enemy that chases the player",
                "res": [
                    [
                        "Godot NavigationServer",
                        "https://docs.godotengine.org/en/stable/tutorials/navigation/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-i-1-0",
                        "t": "State machines",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-1-1",
                        "t": "Pathfinding (NavigationAgent)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-1-2",
                        "t": "Enemy behaviour",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-i-2",
                "t": "Save & Load System",
                "time": "1 week",
                "d": "Implement a full save/load system with multiple slots",
                "res": [
                    [
                        "Godot Save Games",
                        "https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-i-2-0",
                        "t": "JSON save files",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-2-1",
                        "t": "ConfigFile",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-2-2",
                        "t": "Encryption basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-i-3",
                "t": "Shader Basics",
                "time": "2 weeks",
                "d": "Write a custom outline shader for your player character",
                "res": [
                    [
                        "Godot Shaders",
                        "https://docs.godotengine.org/en/stable/tutorials/shaders/"
                    ],
                    [
                        "The Book of Shaders",
                        "https://thebookofshaders.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-i-3-0",
                        "t": "CanvasItem shaders",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-3-1",
                        "t": "GLSL basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-3-2",
                        "t": "Colour effects",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-3-3",
                        "t": "Outlines",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-i-4",
                "t": "Game Jam Project",
                "time": "3 weeks",
                "d": "Enter a Ludum Dare or Global Game Jam and finish a game",
                "res": [
                    [
                        "Ludum Dare",
                        "https://ldjam.com/"
                    ],
                    [
                        "itch.io Game Jams",
                        "https://itch.io/jams"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-i-4-0",
                        "t": "Rapid prototyping",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-4-1",
                        "t": "Scope management",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-i-4-2",
                        "t": "Polish vs features",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Game Developer"
    },
    "advanced": {
        "career": "Game Developer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "ga-a-0",
                "t": "Multiplayer Networking",
                "time": "4 weeks",
                "d": "Build a 2-player online game with Godot Multiplayer API",
                "res": [
                    [
                        "Godot Multiplayer Docs",
                        "https://docs.godotengine.org/en/stable/tutorials/networking/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-a-0-0",
                        "t": "ENet / WebSocket",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-0-1",
                        "t": "RPC",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-0-2",
                        "t": "Client-side prediction",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-0-3",
                        "t": "Lag compensation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-a-1",
                "t": "Procedural Generation",
                "time": "3 weeks",
                "d": "Generate an infinite procedural dungeon",
                "res": [],
                "subs": [
                    {
                        "id": "ga-a-1-0",
                        "t": "Noise functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-1-1",
                        "t": "Wave Function Collapse",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-1-2",
                        "t": "Dungeon generation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-a-2",
                "t": "Advanced Rendering",
                "time": "3 weeks",
                "d": "Implement a full-screen post-process bloom + chromatic aberration",
                "res": [
                    [
                        "Godot Advanced Shaders",
                        "https://docs.godotengine.org/en/stable/tutorials/shaders/advanced_postprocessing.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-a-2-0",
                        "t": "Custom post-processing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-2-1",
                        "t": "PBR materials",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-2-2",
                        "t": "LOD systems",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-2-3",
                        "t": "GPU particles",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ga-a-3",
                "t": "Steam / Console Publishing",
                "time": "3 weeks",
                "d": "Integrate Steamworks achievements into your game",
                "res": [
                    [
                        "GodotSteam",
                        "https://godotsteam.com/"
                    ],
                    [
                        "Steam Direct",
                        "https://partner.steamgames.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ga-a-3-0",
                        "t": "Steam Greenlight replaced by Direct",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-3-1",
                        "t": "Achievements API",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ga-a-3-2",
                        "t": "GodotSteam plugin",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Game Developer"
    }
}

DATA_ANALYST = {
    "beginner": {
        "career": "Data Analyst",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "da-b-0",
                "t": "Excel for Data Analysis",
                "time": "2 weeks",
                "d": "Analyze a sales dataset using pivot tables \u00b7 Create a monthly revenue dashboard in Excel",
                "res": [
                    [
                        "Excel for Beginners \u2014 freeCodeCamp YouTube",
                        "https://www.youtube.com/watch?v=Vl0H-qTclOg"
                    ],
                    [
                        "Excel Easy Tutorial",
                        "https://www.excel-easy.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-b-0-0",
                        "t": "Formulas & functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-0-1",
                        "t": "Pivot tables",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-0-2",
                        "t": "VLOOKUP",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-0-3",
                        "t": "Charts & graphs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-0-4",
                        "t": "Conditional formatting",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-b-1",
                "t": "SQL Basics",
                "time": "2 weeks",
                "d": "Answer 10 business questions using SQL \u00b7 Analyze a retail database with JOINs",
                "res": [
                    [
                        "SQLZoo",
                        "https://sqlzoo.net/"
                    ],
                    [
                        "Mode SQL Tutorial",
                        "https://mode.com/sql-tutorial/"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-b-1-0",
                        "t": "SELECT, WHERE, ORDER BY",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-1-1",
                        "t": "GROUP BY & aggregations",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-1-2",
                        "t": "JOINs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-1-3",
                        "t": "Subqueries",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-1-4",
                        "t": "HAVING clause",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-b-2",
                "t": "Python for Data Analysis",
                "time": "3 weeks",
                "d": "Load and clean a Kaggle CSV dataset \u00b7 Calculate summary statistics with Pandas",
                "res": [
                    [
                        "Kaggle Pandas Course (free)",
                        "https://www.kaggle.com/learn/pandas"
                    ],
                    [
                        "Kaggle Python Course (free)",
                        "https://www.kaggle.com/learn/python"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-b-2-0",
                        "t": "Pandas basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-2-1",
                        "t": "NumPy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-2-2",
                        "t": "Data cleaning",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-2-3",
                        "t": "Merging datasets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-2-4",
                        "t": "GroupBy operations",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-b-3",
                "t": "Data Visualization",
                "time": "2 weeks",
                "d": "Create 5 different chart types for one dataset \u00b7 Build a visual EDA report",
                "res": [
                    [
                        "Kaggle Data Visualization (free)",
                        "https://www.kaggle.com/learn/data-visualization"
                    ],
                    [
                        "Seaborn Tutorial",
                        "https://seaborn.pydata.org/tutorial.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-b-3-0",
                        "t": "Matplotlib",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-3-1",
                        "t": "Seaborn",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-3-2",
                        "t": "Chart types",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-3-3",
                        "t": "Storytelling with data",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-b-3-4",
                        "t": "Color and design basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Data Analyst"
    },
    "intermediate": {
        "career": "Data Analyst",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "da-i-0",
                "t": "Advanced SQL",
                "time": "2 weeks",
                "d": "Write window function queries for running totals \u00b7 Optimize a slow-running query",
                "res": [
                    [
                        "Advanced SQL for Data Scientists",
                        "https://mode.com/sql-tutorial/sql-window-functions/"
                    ],
                    [
                        "BigQuery Free Tier",
                        "https://cloud.google.com/bigquery/docs/sandbox"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-i-0-0",
                        "t": "Window functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-0-1",
                        "t": "CTEs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-0-2",
                        "t": "Stored procedures",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-0-3",
                        "t": "Query optimization",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-0-4",
                        "t": "BigQuery basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-i-1",
                "t": "Statistics for Analysis",
                "time": "2 weeks",
                "d": "Run an A/B test simulation in Python \u00b7 Test hypothesis on a real dataset",
                "res": [
                    [
                        "StatQuest with Josh Starmer",
                        "https://www.youtube.com/c/joshstarmer"
                    ],
                    [
                        "Khan Academy Statistics",
                        "https://www.khanacademy.org/math/statistics-probability"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-i-1-0",
                        "t": "Descriptive statistics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-1-1",
                        "t": "Hypothesis testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-1-2",
                        "t": "A/B testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-1-3",
                        "t": "Correlation vs causation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-1-4",
                        "t": "Regression basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-i-2",
                "t": "Tableau / Power BI",
                "time": "3 weeks",
                "d": "Build a 3-page executive dashboard in Tableau Public \u00b7 Create an interactive sales report",
                "res": [
                    [
                        "Tableau Public (free)",
                        "https://public.tableau.com/"
                    ],
                    [
                        "Tableau Training Videos",
                        "https://www.tableau.com/learn/training"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-i-2-0",
                        "t": "Connecting data sources",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-2-1",
                        "t": "Building dashboards",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-2-2",
                        "t": "Calculated fields",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-2-3",
                        "t": "Filters & parameters",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-2-4",
                        "t": "Publishing reports",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-i-3",
                "t": "Business Analytics",
                "time": "2 weeks",
                "d": "Perform cohort analysis on an e-commerce dataset \u00b7 Present findings in a 5-slide deck",
                "res": [
                    [
                        "Google Analytics Academy (free)",
                        "https://analytics.google.com/analytics/academy/"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-i-3-0",
                        "t": "KPIs and metrics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-3-1",
                        "t": "Funnel analysis",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-3-2",
                        "t": "Cohort analysis",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-3-3",
                        "t": "Customer segmentation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-3-4",
                        "t": "Presenting insights",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-i-4",
                "t": "End-to-End Analysis Project",
                "time": "3 weeks",
                "d": "Complete a full business analytics case study \u00b7 Present findings to a mock stakeholder",
                "res": [
                    [
                        "Kaggle Datasets",
                        "https://www.kaggle.com/datasets"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-i-4-0",
                        "t": "Problem framing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-4-1",
                        "t": "Data collection",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-4-2",
                        "t": "Cleaning & EDA",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-4-3",
                        "t": "Insights & recommendations",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-i-4-4",
                        "t": "Presentation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Data Analyst"
    },
    "advanced": {
        "career": "Data Analyst",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "da-a-0",
                "t": "Advanced Analytics with Python",
                "time": "3 weeks",
                "d": "Build a sales forecasting model \u00b7 Perform time series decomposition",
                "res": [
                    [
                        "Facebook Prophet Docs",
                        "https://facebook.github.io/prophet/"
                    ],
                    [
                        "Statsmodels Tutorial",
                        "https://www.statsmodels.org/stable/gettingstarted.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-a-0-0",
                        "t": "Pandas advanced (multi-index, reshape)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-0-1",
                        "t": "Scipy for statistics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-0-2",
                        "t": "Statsmodels",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-0-3",
                        "t": "Time series analysis",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-0-4",
                        "t": "Forecasting with Prophet",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-a-1",
                "t": "Data Engineering for Analysts",
                "time": "3 weeks",
                "d": "Build a simple ETL pipeline \u00b7 Create a dbt model for a dataset",
                "res": [
                    [
                        "dbt Learn (free)",
                        "https://courses.getdbt.com/"
                    ],
                    [
                        "Modern Data Stack Guide",
                        "https://www.moderndatastack.xyz/"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-a-1-0",
                        "t": "ETL pipelines",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-1-1",
                        "t": "Data warehousing concepts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-1-2",
                        "t": "dbt (data build tool)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-1-3",
                        "t": "Airflow basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-1-4",
                        "t": "Data modeling",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-a-2",
                "t": "Machine Learning for Analysts",
                "time": "3 weeks",
                "d": "Build a customer churn prediction model \u00b7 Segment customers with K-Means clustering",
                "res": [
                    [
                        "Kaggle ML Course (free)",
                        "https://www.kaggle.com/learn/intro-to-machine-learning"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-a-2-0",
                        "t": "Regression models",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-2-1",
                        "t": "Classification",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-2-2",
                        "t": "Clustering for segmentation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-2-3",
                        "t": "Feature importance",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-2-4",
                        "t": "Model interpretation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-a-3",
                "t": "Advanced Visualization & Storytelling",
                "time": "2 weeks",
                "d": "Build an interactive web dashboard with Plotly Dash \u00b7 Tell a data story in 3 charts",
                "res": [
                    [
                        "Plotly Dash Tutorial",
                        "https://dash.plotly.com/tutorial"
                    ],
                    [
                        "Storytelling with Data book summary",
                        "https://www.storytellingwithdata.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-a-3-0",
                        "t": "Plotly & Dash",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-3-1",
                        "t": "D3.js basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-3-2",
                        "t": "Executive storytelling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-3-3",
                        "t": "Data journalism techniques",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "da-a-4",
                "t": "Portfolio & Interview Prep",
                "time": "2 weeks",
                "d": "Solve 20 SQL interview questions \u00b7 Publish 2 analysis projects on GitHub/Kaggle",
                "res": [
                    [
                        "LeetCode SQL",
                        "https://leetcode.com/problemset/database/"
                    ],
                    [
                        "DataLemur SQL Interview Questions",
                        "https://datalemur.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "da-a-4-0",
                        "t": "Case study interviews",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-4-1",
                        "t": "SQL interview questions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-4-2",
                        "t": "Portfolio presentation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "da-a-4-3",
                        "t": "Business case walkthroughs",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Data Analyst"
    }
}

CLOUD_ENGINEER = {
    "beginner": {
        "career": "Cloud Engineer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "ce-b-0",
                "t": "Cloud Fundamentals",
                "time": "1 week",
                "d": "Create a free AWS account \u00b7 Explore the AWS console and identify 10 services",
                "res": [
                    [
                        "AWS Cloud Practitioner Essentials (free)",
                        "https://aws.amazon.com/training/digital/aws-cloud-practitioner-essentials/"
                    ],
                    [
                        "Google Cloud Skills Boost (free tier)",
                        "https://cloudskillsboost.google/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-b-0-0",
                        "t": "What is cloud computing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-0-1",
                        "t": "IaaS vs PaaS vs SaaS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-0-2",
                        "t": "Public vs private vs hybrid",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-0-3",
                        "t": "Major providers (AWS, GCP, Azure)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-0-4",
                        "t": "Cloud pricing models",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-b-1",
                "t": "Linux & Bash for Cloud",
                "time": "2 weeks",
                "d": "Write a bash script to automate file backups \u00b7 Connect to an EC2 instance via SSH",
                "res": [
                    [
                        "Linux Command Line Book (free)",
                        "https://linuxcommand.org/tlcl.php"
                    ],
                    [
                        "OverTheWire Bandit (Linux practice)",
                        "https://overthewire.org/wargames/bandit/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-b-1-0",
                        "t": "Shell commands",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-1-1",
                        "t": "File permissions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-1-2",
                        "t": "Bash scripting",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-1-3",
                        "t": "SSH",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-1-4",
                        "t": "Process management",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-b-2",
                "t": "AWS Core Services",
                "time": "3 weeks",
                "d": "Launch an EC2 instance and host a webpage \u00b7 Upload files to S3 and set permissions",
                "res": [
                    [
                        "AWS Free Tier",
                        "https://aws.amazon.com/free/"
                    ],
                    [
                        "AWS Skill Builder (free courses)",
                        "https://skillbuilder.aws/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-b-2-0",
                        "t": "EC2 (virtual machines)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-2-1",
                        "t": "S3 (object storage)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-2-2",
                        "t": "VPC (networking)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-2-3",
                        "t": "IAM (identity & access)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-2-4",
                        "t": "RDS (databases)",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-b-3",
                "t": "Networking Basics",
                "time": "2 weeks",
                "d": "Set up a custom VPC with public and private subnets \u00b7 Configure a security group",
                "res": [
                    [
                        "AWS Networking Fundamentals",
                        "https://aws.amazon.com/getting-started/projects/build-wordpress-website/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-b-3-0",
                        "t": "TCP/IP",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-3-1",
                        "t": "DNS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-3-2",
                        "t": "HTTP/HTTPS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-3-3",
                        "t": "Load balancers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-b-3-4",
                        "t": "CDN concepts",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Cloud Engineer"
    },
    "intermediate": {
        "career": "Cloud Engineer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "ce-i-0",
                "t": "Infrastructure as Code (Terraform)",
                "time": "3 weeks",
                "d": "Provision an EC2 + RDS setup with Terraform \u00b7 Use Terraform modules for reusability",
                "res": [
                    [
                        "Terraform Learn",
                        "https://developer.hashicorp.com/terraform/tutorials"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-i-0-0",
                        "t": "Terraform basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-0-1",
                        "t": "Providers & resources",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-0-2",
                        "t": "State management",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-0-3",
                        "t": "Modules",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-0-4",
                        "t": "Workspaces",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-i-1",
                "t": "Containers & Docker",
                "time": "2 weeks",
                "d": "Containerize a Flask app \u00b7 Push image to ECR and run on ECS",
                "res": [
                    [
                        "Docker Get Started",
                        "https://docs.docker.com/get-started/"
                    ],
                    [
                        "Play with Docker (free)",
                        "https://labs.play-with-docker.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-i-1-0",
                        "t": "Docker images & containers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-1-1",
                        "t": "Dockerfile",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-1-2",
                        "t": "Docker Compose",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-1-3",
                        "t": "Amazon ECR",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-1-4",
                        "t": "ECS basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-i-2",
                "t": "Kubernetes on Cloud",
                "time": "3 weeks",
                "d": "Deploy a multi-container app on EKS \u00b7 Set up horizontal pod autoscaling",
                "res": [
                    [
                        "Kubernetes.io Tutorials",
                        "https://kubernetes.io/docs/tutorials/"
                    ],
                    [
                        "KodeKloud (free tier)",
                        "https://kodekloud.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-i-2-0",
                        "t": "Pods, Deployments, Services",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-2-1",
                        "t": "Amazon EKS / Google GKE",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-2-2",
                        "t": "Helm charts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-2-3",
                        "t": "ConfigMaps & Secrets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-2-4",
                        "t": "Auto-scaling",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-i-3",
                "t": "CI/CD in the Cloud",
                "time": "2 weeks",
                "d": "Build a full CI/CD pipeline from GitHub to AWS ECS",
                "res": [
                    [
                        "GitHub Actions Docs",
                        "https://docs.github.com/en/actions"
                    ],
                    [
                        "AWS CodePipeline Tutorial",
                        "https://docs.aws.amazon.com/codepipeline/latest/userguide/tutorials.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-i-3-0",
                        "t": "AWS CodePipeline",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-3-1",
                        "t": "GitHub Actions with AWS",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-3-2",
                        "t": "Blue/green deployments",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-3-3",
                        "t": "Infrastructure pipelines",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-i-4",
                "t": "Cloud Security",
                "time": "2 weeks",
                "d": "Audit an AWS account for security issues using Prowler",
                "res": [
                    [
                        "AWS Security Best Practices",
                        "https://docs.aws.amazon.com/security/"
                    ],
                    [
                        "Prowler (free AWS security tool)",
                        "https://github.com/prowler-cloud/prowler"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-i-4-0",
                        "t": "IAM best practices",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-4-1",
                        "t": "Security groups & NACLs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-4-2",
                        "t": "AWS WAF",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-4-3",
                        "t": "Secrets Manager",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-i-4-4",
                        "t": "Compliance basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Cloud Engineer"
    },
    "advanced": {
        "career": "Cloud Engineer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "ce-a-0",
                "t": "Multi-Cloud Architecture",
                "time": "3 weeks",
                "d": "Design a multi-cloud architecture for high availability",
                "res": [
                    [
                        "Cloud Architecture Center (Google)",
                        "https://cloud.google.com/architecture"
                    ],
                    [
                        "AWS Well-Architected Framework",
                        "https://aws.amazon.com/architecture/well-architected/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-a-0-0",
                        "t": "AWS vs GCP vs Azure comparison",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-0-1",
                        "t": "Multi-cloud strategy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-0-2",
                        "t": "Cloud-agnostic tools",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-0-3",
                        "t": "Disaster recovery",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-0-4",
                        "t": "Cost optimization",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-a-1",
                "t": "Serverless Architecture",
                "time": "2 weeks",
                "d": "Build a serverless API with Lambda + API Gateway + DynamoDB",
                "res": [
                    [
                        "Serverless Framework Docs",
                        "https://www.serverless.com/framework/docs"
                    ],
                    [
                        "AWS Lambda Docs",
                        "https://docs.aws.amazon.com/lambda/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-a-1-0",
                        "t": "AWS Lambda",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-1-1",
                        "t": "API Gateway",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-1-2",
                        "t": "Event-driven architecture",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-1-3",
                        "t": "Step Functions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-1-4",
                        "t": "Serverless Framework",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-a-2",
                "t": "Site Reliability Engineering (SRE)",
                "time": "3 weeks",
                "d": "Set up Prometheus + Grafana monitoring stack \u00b7 Run a chaos experiment with LitmusChaos",
                "res": [
                    [
                        "Google SRE Book (free)",
                        "https://sre.google/sre-book/table-of-contents/"
                    ],
                    [
                        "Grafana Labs Tutorials",
                        "https://grafana.com/tutorials/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-a-2-0",
                        "t": "SLOs, SLAs, SLIs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-2-1",
                        "t": "Error budgets",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-2-2",
                        "t": "Observability (Prometheus, Grafana)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-2-3",
                        "t": "Chaos engineering",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-2-4",
                        "t": "On-call practices",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ce-a-3",
                "t": "Cloud Certifications Prep",
                "time": "4 weeks",
                "d": "Score 80%+ on 3 AWS SAA practice exams \u00b7 Design a full architecture for an e-commerce platform",
                "res": [
                    [
                        "AWS Exam Readiness (free)",
                        "https://aws.amazon.com/training/digital/aws-exam-readiness/"
                    ],
                    [
                        "ExamTopics AWS Practice Questions",
                        "https://www.examtopics.com/exams/amazon/aws-certified-solutions-architect-associate/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ce-a-3-0",
                        "t": "AWS Solutions Architect Associate",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-3-1",
                        "t": "Practice exams",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-3-2",
                        "t": "Architecture scenarios",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ce-a-3-3",
                        "t": "Cost estimation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Cloud Engineer"
    }
}

AR_VR = {
    "beginner": {
        "career": "AR/VR Developer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "ar-b-0",
                "t": "3D Fundamentals",
                "time": "1 week",
                "d": "Explore a 3D scene in Blender \u00b7 Create a simple 3D object with textures",
                "res": [
                    [
                        "Blender Beginner Tutorial (free)",
                        "https://www.youtube.com/watch?v=nIoXOplUvAw"
                    ],
                    [
                        "Blender.org (free software)",
                        "https://www.blender.org/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-b-0-0",
                        "t": "3D coordinate systems",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-0-1",
                        "t": "Meshes & polygons",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-0-2",
                        "t": "Textures & materials",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-0-3",
                        "t": "Lighting basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-0-4",
                        "t": "Camera concepts",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-b-1",
                "t": "Unity Basics",
                "time": "3 weeks",
                "d": "Build a simple 3D game (collect coins) \u00b7 Create a basic VR scene in Unity",
                "res": [
                    [
                        "Unity Learn (free)",
                        "https://learn.unity.com/"
                    ],
                    [
                        "Unity Essentials Pathway",
                        "https://learn.unity.com/pathway/unity-essentials"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-b-1-0",
                        "t": "Unity Editor overview",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-1-1",
                        "t": "GameObjects & components",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-1-2",
                        "t": "C# scripting basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-1-3",
                        "t": "Physics & colliders",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-1-4",
                        "t": "Scenes & prefabs",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-b-2",
                "t": "AR Basics with AR Foundation",
                "time": "2 weeks",
                "d": "Build an AR app that places a 3D object on a flat surface \u00b7 Create a simple AR business card",
                "res": [
                    [
                        "Unity AR Foundation Docs",
                        "https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@latest"
                    ],
                    [
                        "Google ARCore Intro",
                        "https://developers.google.com/ar/develop"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-b-2-0",
                        "t": "AR concepts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-2-1",
                        "t": "Plane detection",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-2-2",
                        "t": "Image tracking",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-2-3",
                        "t": "AR Foundation setup",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-2-4",
                        "t": "ARCore / ARKit",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-b-3",
                "t": "VR Basics with XR Toolkit",
                "time": "2 weeks",
                "d": "Build a basic VR environment with interactable objects \u00b7 Implement VR locomotion",
                "res": [
                    [
                        "Unity XR Toolkit Docs",
                        "https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@latest"
                    ],
                    [
                        "Meta Quest Developer Hub",
                        "https://developer.oculus.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-b-3-0",
                        "t": "VR interaction design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-3-1",
                        "t": "XR Interaction Toolkit",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-3-2",
                        "t": "Controllers & raycasting",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-3-3",
                        "t": "Teleportation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-b-3-4",
                        "t": "VR comfort guidelines",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "AR/VR Developer"
    },
    "intermediate": {
        "career": "AR/VR Developer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "ar-i-0",
                "t": "Advanced Unity & C#",
                "time": "3 weeks",
                "d": "Build a complete VR game with a score system \u00b7 Implement an inventory system",
                "res": [
                    [
                        "Unity Advanced Programming",
                        "https://learn.unity.com/pathway/junior-programmer"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-i-0-0",
                        "t": "Object-oriented design in Unity",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-0-1",
                        "t": "Scriptable Objects",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-0-2",
                        "t": "Unity Events",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-0-3",
                        "t": "Coroutines",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-0-4",
                        "t": "Optimization techniques",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-i-1",
                "t": "3D Modeling for XR",
                "time": "2 weeks",
                "d": "Create a low-poly environment optimized for VR \u00b7 Export and import model into Unity",
                "res": [
                    [
                        "Blender Guru Donut Tutorial",
                        "https://www.youtube.com/watch?v=nIoXOplUvAw"
                    ],
                    [
                        "Sketchfab (3D model library)",
                        "https://sketchfab.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-i-1-0",
                        "t": "Low-poly modeling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-1-1",
                        "t": "UV unwrapping",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-1-2",
                        "t": "PBR materials",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-1-3",
                        "t": "GLTF/GLB format",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-1-4",
                        "t": "Polygon budgets for VR",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-i-2",
                "t": "Spatial Audio & Haptics",
                "time": "1 week",
                "d": "Implement 3D spatial audio in a VR scene",
                "res": [
                    [
                        "Meta Spatial Audio SDK",
                        "https://developer.oculus.com/documentation/unity/audio-ovrsource/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-i-2-0",
                        "t": "3D spatial audio",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-2-1",
                        "t": "Oculus Audio SDK",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-2-2",
                        "t": "Haptic feedback basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-2-3",
                        "t": "Audio design for immersion",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-i-3",
                "t": "WebXR Development",
                "time": "2 weeks",
                "d": "Build a WebXR experience accessible from any browser \u00b7 Create an A-Frame VR scene",
                "res": [
                    [
                        "A-Frame (free framework)",
                        "https://aframe.io/"
                    ],
                    [
                        "WebXR Device API",
                        "https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-i-3-0",
                        "t": "WebXR API",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-3-1",
                        "t": "Three.js for 3D",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-3-2",
                        "t": "A-Frame framework",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-3-3",
                        "t": "Browser-based AR/VR",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-3-4",
                        "t": "Progressive Web XR",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-i-4",
                "t": "XR Portfolio Project",
                "time": "4 weeks",
                "d": "Build and publish a complete AR or VR app \u00b7 Get feedback from 5 real users",
                "res": [
                    [
                        "Meta Quest App Lab",
                        "https://developer.oculus.com/blog/introducing-app-lab-a-new-way-to-distribute-oculus-quest-apps/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-i-4-0",
                        "t": "Full XR application design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-4-1",
                        "t": "User testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-4-2",
                        "t": "Performance profiling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-i-4-3",
                        "t": "App Store submission",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "AR/VR Developer"
    },
    "advanced": {
        "career": "AR/VR Developer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "ar-a-0",
                "t": "Hand Tracking & Body Tracking",
                "time": "2 weeks",
                "d": "Build a hand-tracking VR interface without controllers",
                "res": [
                    [
                        "Meta Hand Tracking Docs",
                        "https://developer.oculus.com/documentation/unity/unity-handtracking/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-a-0-0",
                        "t": "Meta Hand Tracking SDK",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-0-1",
                        "t": "Gesture recognition",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-0-2",
                        "t": "Full body avatars",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-0-3",
                        "t": "Face tracking",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-0-4",
                        "t": "Eye tracking",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-a-1",
                "t": "AI in XR",
                "time": "3 weeks",
                "d": "Build an AR app that detects real-world objects using ML Kit",
                "res": [
                    [
                        "Google ML Kit (free)",
                        "https://developers.google.com/ml-kit"
                    ],
                    [
                        "Unity Sentis (AI in Unity)",
                        "https://docs.unity3d.com/Packages/com.unity.sentis@latest"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-a-1-0",
                        "t": "AI NPCs in VR",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-1-1",
                        "t": "Computer vision for AR",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-1-2",
                        "t": "Object detection (YOLO) in AR",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-1-3",
                        "t": "Generative AI for XR content",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-a-2",
                "t": "Multiplayer XR",
                "time": "3 weeks",
                "d": "Build a multiplayer VR meeting room",
                "res": [
                    [
                        "Photon PUN2 Docs",
                        "https://doc.photonengine.com/pun/current/getting-started/pun-intro"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-a-2-0",
                        "t": "Photon PUN2",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-2-1",
                        "t": "Shared AR spaces",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-2-2",
                        "t": "Avatar synchronization",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-2-3",
                        "t": "Latency management",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-2-4",
                        "t": "Voice chat in VR",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ar-a-3",
                "t": "Unreal Engine for XR",
                "time": "4 weeks",
                "d": "Port a Unity VR project concept to Unreal Engine",
                "res": [
                    [
                        "Unreal Engine Online Learning (free)",
                        "https://www.unrealengine.com/en-US/onlinelearning-courses"
                    ]
                ],
                "subs": [
                    {
                        "id": "ar-a-3-0",
                        "t": "Unreal Engine basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-3-1",
                        "t": "Blueprints",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-3-2",
                        "t": "VR template",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-3-3",
                        "t": "Nanite & Lumen for XR",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ar-a-3-4",
                        "t": "Pixel streaming",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "AR/VR Developer"
    }
}

UI_UX = {
    "beginner": {
        "career": "UI/UX Designer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "ux-b-0",
                "t": "Design Fundamentals",
                "time": "1 week",
                "d": "Analyze the design of 5 popular apps \u00b7 Create a mood board for a mobile app",
                "res": [
                    [
                        "Google UX Design Certificate (audit free)",
                        "https://www.coursera.org/professional-certificates/google-ux-design"
                    ],
                    [
                        "Laws of UX",
                        "https://lawsofux.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-b-0-0",
                        "t": "Color theory",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-0-1",
                        "t": "Typography basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-0-2",
                        "t": "Visual hierarchy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-0-3",
                        "t": "Grid systems",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-0-4",
                        "t": "White space",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-b-1",
                "t": "Figma Basics",
                "time": "2 weeks",
                "d": "Design a mobile login screen in Figma \u00b7 Create a simple clickable prototype",
                "res": [
                    [
                        "Figma Learn (free)",
                        "https://help.figma.com/hc/en-us/categories/360002051613"
                    ],
                    [
                        "Figma Tutorials YouTube",
                        "https://www.youtube.com/@Figma"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-b-1-0",
                        "t": "Figma interface",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-1-1",
                        "t": "Frames & layers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-1-2",
                        "t": "Components & variants",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-1-3",
                        "t": "Auto layout",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-1-4",
                        "t": "Prototyping basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-b-2",
                "t": "UX Research Basics",
                "time": "2 weeks",
                "d": "Create a user persona for a food delivery app \u00b7 Map the user journey for online shopping",
                "res": [
                    [
                        "Nielsen Norman Group Articles (free)",
                        "https://www.nngroup.com/articles/"
                    ],
                    [
                        "UX Collective (free articles)",
                        "https://uxdesign.cc/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-b-2-0",
                        "t": "User interviews",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-2-1",
                        "t": "Surveys",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-2-2",
                        "t": "Personas",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-2-3",
                        "t": "User journey mapping",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-2-4",
                        "t": "Empathy maps",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-b-3",
                "t": "Wireframing & Prototyping",
                "time": "2 weeks",
                "d": "Wireframe a complete e-commerce app (5 screens) \u00b7 Test prototype with 3 real users",
                "res": [
                    [
                        "Figma Prototyping Guide",
                        "https://help.figma.com/hc/en-us/articles/360040314193"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-b-3-0",
                        "t": "Low-fidelity wireframes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-3-1",
                        "t": "High-fidelity mockups",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-3-2",
                        "t": "Interactive prototypes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-3-3",
                        "t": "Usability testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-b-3-4",
                        "t": "Design handoff",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "UI/UX Designer"
    },
    "intermediate": {
        "career": "UI/UX Designer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "ux-i-0",
                "t": "Design Systems",
                "time": "2 weeks",
                "d": "Build a complete design system for a SaaS product \u00b7 Document all components with usage guidelines",
                "res": [
                    [
                        "Material Design 3 (Google)",
                        "https://m3.material.io/"
                    ],
                    [
                        "Apple Human Interface Guidelines",
                        "https://developer.apple.com/design/human-interface-guidelines/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-i-0-0",
                        "t": "Component libraries",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-0-1",
                        "t": "Design tokens",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-0-2",
                        "t": "Style guides",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-0-3",
                        "t": "Atomic design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-0-4",
                        "t": "Figma variables",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-i-1",
                "t": "Advanced UX Research",
                "time": "2 weeks",
                "d": "Conduct a usability test and write a report \u00b7 Run an A/B test on two button designs",
                "res": [
                    [
                        "Maze (free usability testing)",
                        "https://maze.co/"
                    ],
                    [
                        "UXtweak (free research tool)",
                        "https://www.uxtweak.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-i-1-0",
                        "t": "A/B testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-1-1",
                        "t": "Card sorting",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-1-2",
                        "t": "Tree testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-1-3",
                        "t": "Eye tracking concepts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-1-4",
                        "t": "Quantitative UX metrics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-i-2",
                "t": "Interaction Design",
                "time": "2 weeks",
                "d": "Design 5 micro-interactions for a mobile app \u00b7 Create an animated onboarding flow",
                "res": [
                    [
                        "Figma Smart Animate Tutorial",
                        "https://help.figma.com/hc/en-us/articles/360039818874"
                    ],
                    [
                        "UI Movement (inspiration)",
                        "https://uimovement.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-i-2-0",
                        "t": "Micro-interactions",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-2-1",
                        "t": "Motion design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-2-2",
                        "t": "Figma animations",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-2-3",
                        "t": "Principle of least surprise",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-2-4",
                        "t": "Feedback & affordance",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-i-3",
                "t": "UX Writing",
                "time": "1 week",
                "d": "Rewrite 10 confusing error messages \u00b7 Write onboarding copy for a productivity app",
                "res": [
                    [
                        "UX Writing Hub (free)",
                        "https://uxwritinghub.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-i-3-0",
                        "t": "Microcopy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-3-1",
                        "t": "Error messages",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-3-2",
                        "t": "CTA writing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-3-3",
                        "t": "Onboarding copy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-3-4",
                        "t": "Tone & voice",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-i-4",
                "t": "Portfolio & Case Studies",
                "time": "3 weeks",
                "d": "Write a complete case study for your best project \u00b7 Publish portfolio on Behance or personal site",
                "res": [
                    [
                        "Behance (free portfolio)",
                        "https://www.behance.net/"
                    ],
                    [
                        "Dribbble",
                        "https://dribbble.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-i-4-0",
                        "t": "UX case study structure",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-4-1",
                        "t": "Problem \u2192 Process \u2192 Solution",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-4-2",
                        "t": "Behance / Dribbble portfolio",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-i-4-3",
                        "t": "Portfolio website",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "UI/UX Designer"
    },
    "advanced": {
        "career": "UI/UX Designer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "ux-a-0",
                "t": "Strategic UX & Product Thinking",
                "time": "3 weeks",
                "d": "Define OKRs for a UX project \u00b7 Present a design strategy to a mock executive team",
                "res": [
                    [
                        "Lean UX (book summary)",
                        "https://www.nngroup.com/articles/lean-ux/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-a-0-0",
                        "t": "Jobs-to-be-done framework",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-0-1",
                        "t": "OKRs for UX",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-0-2",
                        "t": "Design strategy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-0-3",
                        "t": "Business impact of UX",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-0-4",
                        "t": "Stakeholder management",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-a-1",
                "t": "Accessibility & Inclusive Design",
                "time": "2 weeks",
                "d": "Audit an existing app for accessibility issues \u00b7 Redesign 3 screens to meet WCAG AA standard",
                "res": [
                    [
                        "WebAIM (free accessibility tool)",
                        "https://webaim.org/"
                    ],
                    [
                        "WCAG 2.1 Guidelines",
                        "https://www.w3.org/WAI/WCAG21/quickref/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-a-1-0",
                        "t": "WCAG 2.1 guidelines",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-1-1",
                        "t": "Screen reader design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-1-2",
                        "t": "Color contrast",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-1-3",
                        "t": "Motor accessibility",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-1-4",
                        "t": "Cognitive accessibility",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-a-2",
                "t": "Design Leadership",
                "time": "2 weeks",
                "d": "Facilitate a design sprint for a real problem \u00b7 Write a design brief and share with a team",
                "res": [
                    [
                        "Design Sprint Kit (Google)",
                        "https://designsprintkit.withgoogle.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-a-2-0",
                        "t": "Design critique facilitation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-2-1",
                        "t": "Mentoring junior designers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-2-2",
                        "t": "Design sprints",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-2-3",
                        "t": "Cross-functional collaboration",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-2-4",
                        "t": "Design documentation",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "ux-a-3",
                "t": "Emerging UX (AI, Voice, XR)",
                "time": "3 weeks",
                "d": "Design a voice interface for a smart home app \u00b7 Prototype an AR shopping experience",
                "res": [
                    [
                        "Designing Voice Interfaces (Nielsen Norman)",
                        "https://www.nngroup.com/articles/voice-interfaces/"
                    ]
                ],
                "subs": [
                    {
                        "id": "ux-a-3-0",
                        "t": "AI-powered design tools",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-3-1",
                        "t": "Voice UI design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-3-2",
                        "t": "Conversational UX",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-3-3",
                        "t": "AR/VR UX principles",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "ux-a-3-4",
                        "t": "Zero UI",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "UI/UX Designer"
    }
}

EMBEDDED = {
    "beginner": {
        "career": "Embedded Systems Engineer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "em-b-0",
                "t": "Electronics Fundamentals",
                "time": "1 week",
                "d": "Build a simple LED blinking circuit on a breadboard \u00b7 Calculate resistor values for an LED circuit",
                "res": [
                    [
                        "All About Circuits (free)",
                        "https://www.allaboutcircuits.com/"
                    ],
                    [
                        "Electronics Tutorials",
                        "https://www.electronics-tutorials.ws/"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-b-0-0",
                        "t": "Voltage, current, resistance",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-0-1",
                        "t": "Ohm's law",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-0-2",
                        "t": "Basic circuits",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-0-3",
                        "t": "Breadboarding",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-0-4",
                        "t": "Common components (resistors, capacitors, LEDs)",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-b-1",
                "t": "Arduino Programming",
                "time": "3 weeks",
                "d": "Build a temperature monitor with DHT11 sensor \u00b7 Control an LED brightness with a potentiometer",
                "res": [
                    [
                        "Arduino Official Tutorials",
                        "https://docs.arduino.cc/built-in-examples/"
                    ],
                    [
                        "Arduino Project Hub",
                        "https://create.arduino.cc/projecthub"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-b-1-0",
                        "t": "Arduino IDE setup",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-1-1",
                        "t": "Digital I/O",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-1-2",
                        "t": "Analog I/O",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-1-3",
                        "t": "PWM",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-1-4",
                        "t": "Serial communication",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-1-5",
                        "t": "Sensors & actuators",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-b-2",
                "t": "C Programming for Embedded",
                "time": "3 weeks",
                "d": "Write a C program to toggle GPIO using bit manipulation \u00b7 Implement a simple state machine in C",
                "res": [
                    [
                        "Embedded C Programming (free)",
                        "https://www.learn-c.org/"
                    ],
                    [
                        "Barr Group Embedded C Coding Standard",
                        "https://barrgroup.com/embedded-systems/books/embedded-c-coding-standard"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-b-2-0",
                        "t": "Pointers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-2-1",
                        "t": "Bit manipulation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-2-2",
                        "t": "Structs",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-2-3",
                        "t": "Memory management",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-2-4",
                        "t": "Volatile keyword",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-2-5",
                        "t": "Interrupt basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-b-3",
                "t": "Microcontroller Basics",
                "time": "1 week",
                "d": "Set up ESP32 development environment \u00b7 Blink an LED on ESP32 using ESP-IDF",
                "res": [
                    [
                        "ESP32 Getting Started",
                        "https://docs.espressif.com/projects/esp-idf/en/latest/esp32/get-started/"
                    ],
                    [
                        "Random Nerd Tutorials (ESP32)",
                        "https://randomnerdtutorials.com/esp32/"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-b-3-0",
                        "t": "MCU architecture",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-3-1",
                        "t": "GPIO",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-3-2",
                        "t": "Timers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-3-3",
                        "t": "UART/I2C/SPI",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-b-3-4",
                        "t": "STM32 vs ESP32 vs Arduino",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Embedded Systems Engineer"
    },
    "intermediate": {
        "career": "Embedded Systems Engineer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "em-i-0",
                "t": "RTOS (Real-Time Operating Systems)",
                "time": "3 weeks",
                "d": "Implement a producer-consumer system with FreeRTOS queues \u00b7 Create a multi-task LED control system",
                "res": [
                    [
                        "FreeRTOS Official Docs",
                        "https://www.freertos.org/Documentation/RTOS_book.html"
                    ],
                    [
                        "Mastering FreeRTOS (free PDF)",
                        "https://www.freertos.org/Documentation/Mastering-the-FreeRTOS-Real-Time-Kernel.v1.1.0.pdf"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-i-0-0",
                        "t": "FreeRTOS basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-0-1",
                        "t": "Tasks & scheduling",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-0-2",
                        "t": "Queues & semaphores",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-0-3",
                        "t": "Mutexes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-0-4",
                        "t": "Interrupt handling in RTOS",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-i-1",
                "t": "Communication Protocols",
                "time": "2 weeks",
                "d": "Communicate between two STM32 boards via SPI \u00b7 Read sensor data over I2C",
                "res": [
                    [
                        "Serial Protocols Explained (DigiKey)",
                        "https://www.digikey.com/en/blog/uart-i2c-spi-serial-peripheral-interfaces"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-i-1-0",
                        "t": "UART deep dive",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-1-1",
                        "t": "SPI master/slave",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-1-2",
                        "t": "I2C addressing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-1-3",
                        "t": "CAN bus basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-1-4",
                        "t": "Modbus",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-i-2",
                "t": "STM32 Development",
                "time": "3 weeks",
                "d": "Build a data logger with STM32 that saves to SD card \u00b7 Implement DMA-based ADC sampling",
                "res": [
                    [
                        "STM32 Getting Started (ST Micro)",
                        "https://www.st.com/en/development-tools/stm32cubeide.html"
                    ],
                    [
                        "ControllersTech STM32 Tutorials",
                        "https://controllerstech.com/stm32-tutorials/"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-i-2-0",
                        "t": "STM32CubeIDE",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-2-1",
                        "t": "HAL library",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-2-2",
                        "t": "GPIO, Timer, ADC",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-2-3",
                        "t": "DMA",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-2-4",
                        "t": "Bootloader basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-i-3",
                "t": "IoT Connectivity",
                "time": "2 weeks",
                "d": "Send sensor data to AWS IoT Core via MQTT \u00b7 Implement OTA firmware update on ESP32",
                "res": [
                    [
                        "AWS IoT Core Docs",
                        "https://docs.aws.amazon.com/iot/"
                    ],
                    [
                        "MQTT Essentials (HiveMQ)",
                        "https://www.hivemq.com/mqtt-essentials/"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-i-3-0",
                        "t": "WiFi with ESP32",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-3-1",
                        "t": "MQTT protocol",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-3-2",
                        "t": "AWS IoT Core",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-3-3",
                        "t": "HTTP REST from MCU",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-i-3-4",
                        "t": "OTA updates",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Embedded Systems Engineer"
    },
    "advanced": {
        "career": "Embedded Systems Engineer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "em-a-0",
                "t": "Linux Embedded Systems",
                "time": "4 weeks",
                "d": "Build a custom Linux image with Buildroot for Raspberry Pi \u00b7 Write a simple Linux kernel module",
                "res": [
                    [
                        "Buildroot Docs",
                        "https://buildroot.org/docs.html"
                    ],
                    [
                        "Linux Device Drivers (free book)",
                        "https://lwn.net/Kernel/LDD3/"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-a-0-0",
                        "t": "Yocto Project",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-0-1",
                        "t": "Buildroot",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-0-2",
                        "t": "Device tree",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-0-3",
                        "t": "Kernel modules",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-0-4",
                        "t": "Linux drivers",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-a-1",
                "t": "DSP & Signal Processing",
                "time": "3 weeks",
                "d": "Implement a low-pass FIR filter on STM32 \u00b7 Perform FFT on ADC samples",
                "res": [
                    [
                        "CMSIS-DSP Library Docs",
                        "https://arm-software.github.io/CMSIS_6/latest/DSP/index.html"
                    ],
                    [
                        "DSP Guide (free book)",
                        "https://www.dspguide.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-a-1-0",
                        "t": "FFT basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-1-1",
                        "t": "Digital filters (FIR/IIR)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-1-2",
                        "t": "ADC/DAC theory",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-1-3",
                        "t": "CMSIS-DSP library",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-1-4",
                        "t": "Audio processing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-a-2",
                "t": "Functional Safety",
                "time": "2 weeks",
                "d": "Apply MISRA C rules to existing code using a linter \u00b7 Design a watchdog timer system",
                "res": [
                    [
                        "MISRA C Guidelines",
                        "https://www.misra.org.uk/"
                    ],
                    [
                        "Automotive Functional Safety Intro",
                        "https://www.renesas.com/us/en/document/whp/introduction-automotive-functional-safety"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-a-2-0",
                        "t": "IEC 61508 / ISO 26262 basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-2-1",
                        "t": "MISRA C coding standard",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-2-2",
                        "t": "Safety integrity levels",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-2-3",
                        "t": "Fault tolerance",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-2-4",
                        "t": "Hardware watchdogs",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "em-a-3",
                "t": "Edge AI on Microcontrollers",
                "time": "3 weeks",
                "d": "Deploy a keyword spotting model on Arduino Nano 33 BLE \u00b7 Train and deploy a gesture classifier",
                "res": [
                    [
                        "Edge Impulse (free)",
                        "https://www.edgeimpulse.com/"
                    ],
                    [
                        "TensorFlow Lite Micro Docs",
                        "https://www.tensorflow.org/lite/microcontrollers"
                    ]
                ],
                "subs": [
                    {
                        "id": "em-a-3-0",
                        "t": "TensorFlow Lite for Microcontrollers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-3-1",
                        "t": "Model quantization",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-3-2",
                        "t": "Edge Impulse",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-3-3",
                        "t": "Neural network on MCU",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "em-a-3-4",
                        "t": "Keyword spotting",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "Embedded Systems Engineer"
    }
}

QA_ENGINEER = {
    "beginner": {
        "career": "QA/Testing Engineer",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "source": "curated",
        "nodes": [
            {
                "id": "qa-b-0",
                "t": "Software Testing Fundamentals",
                "time": "1 week",
                "d": "Write 20 test cases for a login page \u00b7 Document a bug report for a real app",
                "res": [
                    [
                        "ISTQB Foundation Level Syllabus (free)",
                        "https://www.istqb.org/certifications/certified-tester-foundation-level"
                    ],
                    [
                        "Software Testing Help",
                        "https://www.softwaretestinghelp.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-b-0-0",
                        "t": "Types of testing (unit, integration, system, acceptance)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-0-1",
                        "t": "Black box vs white box",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-0-2",
                        "t": "Test case design",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-0-3",
                        "t": "Bug life cycle",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-0-4",
                        "t": "Test plan basics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-b-1",
                "t": "Manual Testing",
                "time": "2 weeks",
                "d": "Manually test a real website and document 10 bugs \u00b7 Write a test plan for a mobile app",
                "res": [
                    [
                        "Guru99 Manual Testing Tutorial",
                        "https://www.guru99.com/manual-testing.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-b-1-0",
                        "t": "Functional testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-1-1",
                        "t": "Regression testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-1-2",
                        "t": "Exploratory testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-1-3",
                        "t": "Boundary value analysis",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-1-4",
                        "t": "Equivalence partitioning",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-b-2",
                "t": "API Testing with Postman",
                "time": "2 weeks",
                "d": "Test a public REST API with 15 test cases \u00b7 Write automated assertions in Postman",
                "res": [
                    [
                        "Postman Learning Center (free)",
                        "https://learning.postman.com/"
                    ],
                    [
                        "ReqRes API for practice",
                        "https://reqres.in/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-b-2-0",
                        "t": "HTTP methods (GET, POST, PUT, DELETE)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-2-1",
                        "t": "Request/response structure",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-2-2",
                        "t": "Postman collections",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-2-3",
                        "t": "Assertions in Postman",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-2-4",
                        "t": "Environment variables",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-b-3",
                "t": "SQL for Testers",
                "time": "2 weeks",
                "d": "Validate database state after 10 API calls \u00b7 Write SQL queries to verify test data",
                "res": [
                    [
                        "SQLZoo (free practice)",
                        "https://sqlzoo.net/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-b-3-0",
                        "t": "SELECT queries",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-3-1",
                        "t": "WHERE clauses",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-3-2",
                        "t": "JOINs for validation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-3-3",
                        "t": "Verifying database changes",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-b-3-4",
                        "t": "Data integrity testing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "QA/Testing Engineer"
    },
    "intermediate": {
        "career": "QA/Testing Engineer",
        "level": "Intermediate",
        "duration": "4 months",
        "hours_per_day": 3,
        "source": "curated",
        "nodes": [
            {
                "id": "qa-i-0",
                "t": "Selenium WebDriver",
                "time": "3 weeks",
                "d": "Automate login and search on a real website \u00b7 Implement Page Object Model for an e-commerce site",
                "res": [
                    [
                        "Selenium Python Docs",
                        "https://selenium-python.readthedocs.io/"
                    ],
                    [
                        "Selenium Official Docs",
                        "https://www.selenium.dev/documentation/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-i-0-0",
                        "t": "Selenium setup with Python",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-0-1",
                        "t": "Locators (XPath, CSS)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-0-2",
                        "t": "Page Object Model",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-0-3",
                        "t": "Waits (explicit/implicit)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-0-4",
                        "t": "Cross-browser testing",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-i-1",
                "t": "Pytest Framework",
                "time": "2 weeks",
                "d": "Write a full test suite for a Flask API using pytest \u00b7 Generate HTML test reports",
                "res": [
                    [
                        "Pytest Official Docs",
                        "https://docs.pytest.org/en/stable/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-i-1-0",
                        "t": "Pytest basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-1-1",
                        "t": "Fixtures",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-1-2",
                        "t": "Parametrize",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-1-3",
                        "t": "Markers",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-1-4",
                        "t": "Conftest.py",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-1-5",
                        "t": "HTML reports",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-i-2",
                "t": "Performance Testing",
                "time": "2 weeks",
                "d": "Load test a web app with 100 concurrent users using Locust \u00b7 Identify performance bottleneck",
                "res": [
                    [
                        "Locust.io (free, Python-based)",
                        "https://locust.io/"
                    ],
                    [
                        "JMeter User Manual",
                        "https://jmeter.apache.org/usermanual/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-i-2-0",
                        "t": "Load testing concepts",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-2-1",
                        "t": "JMeter basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-2-2",
                        "t": "Locust (Python)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-2-3",
                        "t": "Response time analysis",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-2-4",
                        "t": "Bottleneck identification",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-i-3",
                "t": "CI/CD for QA",
                "time": "2 weeks",
                "d": "Set up GitHub Actions to run Selenium tests on every PR \u00b7 Configure quality gates",
                "res": [
                    [
                        "GitHub Actions Docs",
                        "https://docs.github.com/en/actions"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-i-3-0",
                        "t": "GitHub Actions for test automation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-3-1",
                        "t": "Jenkins basics",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-3-2",
                        "t": "Test reporting in CI",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-3-3",
                        "t": "Fail fast strategy",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-3-4",
                        "t": "Quality gates",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-i-4",
                "t": "Mobile Testing",
                "time": "3 weeks",
                "d": "Automate login flow on an Android app with Appium \u00b7 Test for different screen sizes",
                "res": [
                    [
                        "Appium Docs",
                        "https://appium.io/docs/en/latest/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-i-4-0",
                        "t": "Appium setup",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-4-1",
                        "t": "Mobile locators",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-4-2",
                        "t": "Android emulator",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-4-3",
                        "t": "iOS Simulator",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-i-4-4",
                        "t": "Mobile-specific testing (gestures, orientation)",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "QA/Testing Engineer"
    },
    "advanced": {
        "career": "QA/Testing Engineer",
        "level": "Advanced",
        "duration": "5 months",
        "hours_per_day": 4,
        "source": "curated",
        "nodes": [
            {
                "id": "qa-a-0",
                "t": "Test Architecture & Strategy",
                "time": "2 weeks",
                "d": "Design a complete test strategy for a microservices application \u00b7 Implement contract testing",
                "res": [
                    [
                        "Pact Contract Testing (free)",
                        "https://docs.pact.io/"
                    ],
                    [
                        "Test Pyramid by Martin Fowler",
                        "https://martinfowler.com/articles/practical-test-pyramid.html"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-a-0-0",
                        "t": "Test pyramid",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-0-1",
                        "t": "Testing microservices",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-0-2",
                        "t": "Contract testing (Pact)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-0-3",
                        "t": "Shift-left testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-0-4",
                        "t": "Test coverage metrics",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-a-1",
                "t": "Security Testing",
                "time": "3 weeks",
                "d": "Test a vulnerable web app (DVWA) for all OWASP Top 10 \u00b7 Write a security test report",
                "res": [
                    [
                        "OWASP ZAP (free)",
                        "https://www.zaproxy.org/"
                    ],
                    [
                        "DVWA (Damn Vulnerable Web App)",
                        "https://dvwa.co.uk/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-a-1-0",
                        "t": "OWASP Top 10 testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-1-1",
                        "t": "SQL injection testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-1-2",
                        "t": "XSS testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-1-3",
                        "t": "CSRF testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-1-4",
                        "t": "ZAP proxy",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-a-2",
                "t": "AI in Testing",
                "time": "2 weeks",
                "d": "Use AI to generate test cases for an untested module \u00b7 Implement visual regression testing",
                "res": [
                    [
                        "Applitools Visual AI Testing (free tier)",
                        "https://applitools.com/"
                    ],
                    [
                        "Testim (AI testing tool)",
                        "https://www.testim.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-a-2-0",
                        "t": "AI-powered test generation",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-2-1",
                        "t": "Visual testing with AI",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-2-2",
                        "t": "Self-healing tests",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-2-3",
                        "t": "Test data generation with AI",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-2-4",
                        "t": "Testim / Mabl tools",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-a-3",
                "t": "QA Leadership",
                "time": "2 weeks",
                "d": "Create a QA metrics dashboard \u00b7 Write a quality improvement plan for a project",
                "res": [
                    [
                        "QA Lead Skills Guide",
                        "https://www.ministryoftesting.com/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-a-3-0",
                        "t": "Building a QA team",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-3-1",
                        "t": "Metrics (defect density, test coverage)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-3-2",
                        "t": "QA process improvement",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-3-3",
                        "t": "Risk-based testing",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-3-4",
                        "t": "Stakeholder reporting",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            },
            {
                "id": "qa-a-4",
                "t": "Advanced Automation Frameworks",
                "time": "3 weeks",
                "d": "Migrate a Selenium suite to Playwright \u00b7 Implement BDD test scenarios with Behave",
                "res": [
                    [
                        "Playwright Docs (free)",
                        "https://playwright.dev/python/docs/intro"
                    ],
                    [
                        "Cypress Docs",
                        "https://docs.cypress.io/"
                    ]
                ],
                "subs": [
                    {
                        "id": "qa-a-4-0",
                        "t": "Playwright (modern web testing)",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-4-1",
                        "t": "Cypress advanced",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-4-2",
                        "t": "BDD with Behave/Cucumber",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-4-3",
                        "t": "Test data management",
                        "time": "",
                        "d": "",
                        "res": []
                    },
                    {
                        "id": "qa-a-4-4",
                        "t": "Parallel execution",
                        "time": "",
                        "d": "",
                        "res": []
                    }
                ]
            }
        ],
        "goal": "QA/Testing Engineer"
    }
}

ROADMAP_REGISTRY = {
    # ── 16 curated tracks (and their aliases) ──
    "frontend":              FRONTEND,
    "backend":               BACKEND,
    "fullstack":             FULLSTACK,
    "full stack":            FULLSTACK,
    "ai engineer":           AI_ML,
    "machine learning":      AI_ML,
    "ml engineer":           AI_ML,
    "data scientist":        DATA_SCIENTIST,
    "data science":          DATA_SCIENTIST,
    "cyber security":        CYBER_SECURITY,
    "cybersecurity":         CYBER_SECURITY,
    "devops":                DEVOPS,
    "mobile":                MOBILE,
    "android":               MOBILE,
    "ios":                   MOBILE,
    "blockchain":            BLOCKCHAIN,
    "game developer":        GAME_DEV,
    "game development":      GAME_DEV,
    "data analyst":          DATA_ANALYST,
    "cloud engineer":        CLOUD_ENGINEER,
    "cloud computing":       CLOUD_ENGINEER,
    "ar/vr developer":       AR_VR,
    "ar vr developer":       AR_VR,
    "arvr":                  AR_VR,
    "augmented reality":     AR_VR,
    "virtual reality":       AR_VR,
    "ui/ux designer":        UI_UX,
    "ui ux designer":        UI_UX,
    "ux designer":           UI_UX,
    "ui designer":           UI_UX,
    "embedded systems":      EMBEDDED,
    "embedded engineer":     EMBEDDED,
    "iot engineer":          EMBEDDED,
    "qa engineer":           QA_ENGINEER,
    "qa testing":            QA_ENGINEER,
    "software tester":       QA_ENGINEER,
    "testing engineer":      QA_ENGINEER,
}
