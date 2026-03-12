# skills.py
# --------------------------------------------------------------
# This file stores the SKILL_HIERARCHY dictionary.
# It maps each "parent skill" to a list of related child skills,
# frameworks, or tools that fall under it.
#
# Why this matters:
#   A resume might say "Django" instead of "Python".
#   This dictionary lets the system recognize Django as
#   a sub-skill of Python, so it still counts as a match.
# --------------------------------------------------------------

SKILL_HIERARCHY = {
    # ── Programming Languages ─────────────────────────────────
    "python": [
        "django", "flask", "fastapi", "pandas", "numpy", "scipy",
        "matplotlib", "seaborn", "streamlit", "pydantic", "celery"
    ],
    "java": [
        "spring", "spring boot", "hibernate", "jsp", "maven", "gradle",
        "struts", "wicket", "vaadin", "play framework", "micronaut", "quarkus"
    ],
    "javascript": [
        "react", "reactjs", "react.js", "nodejs", "node.js", "angular",
        "angularjs", "vue", "vuejs", "vue.js", "nextjs", "next.js",
        "express", "typescript", "jquery", "svelte", "nuxt"
    ],
    "c++": [
        "qt", "boost", "opencv", "stl", "opengl", "directx", "unreal engine"
    ],
    "c#": [
        ".net", "asp.net", "blazor", "xamarin", "unity", "wpf",
        "winforms", "entity framework", "linq"
    ],
    "ruby": [
        "rails", "ruby on rails", "sinatra", "rspec", "capistrano"
    ],
    "php": [
        "laravel", "symfony", "codeigniter", "wordpress", "magento",
        "zend", "yii", "cakephp"
    ],
    "go": ["gin", "echo", "beego", "fiber", "revel"],
    "swift": ["swiftui", "uikit", "combine", "xcode", "cocoa"],
    "kotlin": ["ktor", "jetpack", "coroutines", "android"],
    "rust": ["actix", "tokio", "rocket", "diesel"],
    "scala": ["akka", "play", "spark", "cats", "zio"],

    # ── Data Science & ML ────────────────────────────────────
    "machine learning": [
        "tensorflow", "pytorch", "scikit-learn", "sklearn", "keras",
        "xgboost", "lightgbm", "catboost", "mlflow", "optuna",
        "hugging face", "transformers", "spacy", "nltk"
    ],
    "deep learning": [
        "tensorflow", "pytorch", "keras", "cnn", "rnn", "lstm",
        "transformer", "bert", "gpt", "attention mechanism"
    ],
    "data science": [
        "pandas", "numpy", "matplotlib", "seaborn", "plotly",
        "jupyter", "anaconda", "scipy", "statsmodels", "bokeh"
    ],
    "computer vision": [
        "opencv", "pillow", "imageio", "detectron", "yolo",
        "torchvision", "albumentations"
    ],
    "nlp": [
        "spacy", "nltk", "transformers", "bert", "gpt", "word2vec",
        "fasttext", "gensim", "textblob"
    ],
    "mlops": [
        "mlflow", "kubeflow", "airflow", "dvc", "bentoml",
        "wandb", "neptune", "sagemaker"
    ],

    # ── Databases ────────────────────────────────────────────
    "sql": [
        "mysql", "postgresql", "sqlite", "oracle", "mssql",
        "sql server", "mariadb", "pl/sql", "t-sql"
    ],
    "nosql": [
        "mongodb", "cassandra", "redis", "dynamodb", "couchdb",
        "elasticsearch", "neo4j", "hbase", "firebase"
    ],
    "database": [
        "mysql", "postgresql", "mongodb", "redis", "sqlite",
        "oracle", "sql server", "cassandra", "dynamodb"
    ],

    # ── Cloud Platforms ──────────────────────────────────────
    "aws": [
        "ec2", "s3", "lambda", "rds", "cloudformation", "eks",
        "ecs", "sagemaker", "dynamodb", "cloudwatch", "iam",
        "route53", "cloudfront", "sns", "sqs"
    ],
    "azure": [
        "azure functions", "azure devops", "cosmos db", "azure ml",
        "azure kubernetes", "azure storage", "power bi", "azure pipelines"
    ],
    "gcp": [
        "bigquery", "google cloud", "gke", "cloud run", "firebase",
        "cloud functions", "pub/sub", "dataflow", "vertex ai"
    ],
    "cloud": [
        "aws", "azure", "gcp", "heroku", "digitalocean", "vercel",
        "netlify", "linode", "cloudflare"
    ],

    # ── DevOps & Infrastructure ──────────────────────────────
    "devops": [
        "docker", "kubernetes", "jenkins", "gitlab ci", "github actions",
        "terraform", "ansible", "puppet", "chef", "nagios",
        "prometheus", "grafana", "elk stack", "helm"
    ],
    "docker": [
        "docker compose", "dockerfile", "docker swarm",
        "container", "containerization"
    ],
    "kubernetes": [
        "k8s", "helm", "kubectl", "minikube", "openshift", "rancher"
    ],
    "ci/cd": [
        "jenkins", "gitlab ci", "github actions", "circleci",
        "travis ci", "bitbucket pipelines", "teamcity", "bamboo",
        "azure pipelines", "argocd"
    ],

    # ── Frontend ─────────────────────────────────────────────
    "frontend": [
        "html", "css", "javascript", "react", "angular", "vue",
        "bootstrap", "tailwind", "sass", "webpack", "babel", "figma"
    ],
    "css": [
        "sass", "scss", "less", "tailwind", "bootstrap",
        "material ui", "styled components", "emotion"
    ],

    # ── Mobile ───────────────────────────────────────────────
    "mobile development": [
        "android", "ios", "react native", "flutter", "xamarin",
        "ionic", "swift", "kotlin", "objective-c"
    ],
    "android": [
        "kotlin", "java", "android studio", "jetpack", "gradle",
        "retrofit", "room", "firebase"
    ],
    "ios": [
        "swift", "objective-c", "xcode", "swiftui", "uikit",
        "core data", "alamofire"
    ],

    # ── Testing ──────────────────────────────────────────────
    "testing": [
        "junit", "pytest", "selenium", "cypress", "jest", "mocha",
        "chai", "testng", "postman", "jmeter", "appium", "playwright"
    ],
    "automation testing": [
        "selenium", "cypress", "playwright", "appium",
        "robot framework", "cucumber", "behave", "testcafe"
    ],

    # ── Version Control ──────────────────────────────────────
    "version control": [
        "git", "github", "gitlab", "bitbucket", "svn", "mercurial"
    ],
    "git": ["github", "gitlab", "bitbucket", "github actions", "git flow"],

    # ── Security ─────────────────────────────────────────────
    "cybersecurity": [
        "penetration testing", "ethical hacking", "kali linux",
        "wireshark", "metasploit", "burp suite", "owasp", "nmap",
        "snort", "ids", "ips", "siem"
    ],

    # ── Big Data ─────────────────────────────────────────────
    "big data": [
        "hadoop", "spark", "kafka", "flink", "hive", "pig",
        "hbase", "zookeeper", "yarn", "mapreduce"
    ],
    "apache spark": [
        "pyspark", "spark sql", "spark streaming", "mllib", "graphx"
    ],

    # ── Agile & Project Management ───────────────────────────
    "agile": [
        "scrum", "kanban", "sprint", "jira", "confluence",
        "retrospective", "standup", "backlog"
    ],
    "project management": [
        "agile", "scrum", "kanban", "waterfall", "pmp", "prince2",
        "jira", "trello", "asana", "ms project"
    ],

    # ── API & Integration ────────────────────────────────────
    "api development": [
        "rest", "restful", "graphql", "grpc", "soap", "openapi",
        "swagger", "postman", "fastapi", "express", "flask"
    ],
    "microservices": [
        "docker", "kubernetes", "api gateway", "service mesh",
        "istio", "consul", "grpc", "rabbitmq", "kafka"
    ],

    # ── Data Engineering ────────────────────────────────────
    "data engineering": [
        "airflow", "spark", "kafka", "dbt", "luigi", "nifi",
        "glue", "fivetran", "stitch", "talend", "informatica"
    ],
    "etl": [
        "airflow", "talend", "informatica", "ssis", "pentaho",
        "nifi", "kafka", "spark", "glue"
    ],

    # ── BI & Analytics ───────────────────────────────────────
    "business intelligence": [
        "power bi", "tableau", "looker", "qlik", "metabase",
        "domo", "sisense", "superset"
    ],
    "data visualization": [
        "tableau", "power bi", "matplotlib", "seaborn", "plotly",
        "d3.js", "grafana", "kibana", "looker"
    ],

    # ── Blockchain ───────────────────────────────────────────
    "blockchain": [
        "ethereum", "solidity", "web3", "hyperledger",
        "smart contract", "truffle", "hardhat", "metamask"
    ],

    # ── Operating Systems ────────────────────────────────────
    "linux": [
        "ubuntu", "centos", "debian", "redhat", "bash",
        "shell script", "cron", "systemd", "grep", "awk", "sed"
    ],

    # ── ERP / CRM ────────────────────────────────────────────
    "sap": [
        "sap hana", "sap s/4", "abap", "sap fiori", "sap bw",
        "sap mm", "sap sd", "sap fico", "sap hr"
    ],
    "salesforce": [
        "apex", "visualforce", "lightning", "soql", "cpq",
        "salesforce crm", "pardot", "marketing cloud"
    ],
}
