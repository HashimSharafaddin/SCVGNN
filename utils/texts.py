class static_texts:
    proj_name = 'SCVGNN'
    proj_desc = 'AI-powered security scanning for Solidity smart contracts — detect vulnerabilities, understand risk, and ship safer Web3 faster.'
    about_us = (
        'SCVGNN is a research-driven smart contract security project focused on helping developers and auditors '
        'quickly spot risky patterns in Solidity code. By combining graph-based representations of contract behavior '
        'with deep learning, SCVGNN produces an automated report that highlights potential vulnerability classes, '
        'confidence, and severity to guide review and remediation.\n\n'
        'Our goal is not to replace manual auditing — it’s to speed it up. Use SCVGNN early in development to catch '
        'issues before deployment, validate fixes after changes, and maintain a searchable history of scans for your team.'
    )


class intro_data:
    intro_one = {
        "title": "Graph-based contract understanding",
        "desc": "SCVGNN models your contract as a graph to capture structure and control-flow patterns that line-by-line rules can miss.",
        "sub_desc": "Upload a .sol file or paste code — the system extracts meaningful representations and prepares them for analysis.",
        "image": "/static/assets/img/image1.svg",
        "link": "#",
    }
    intro_two = {
        "title": "Actionable vulnerability signals",
        "desc": "Get a clear list of suspected vulnerability types with confidence and severity hints so you can prioritize fixes.",
        "sub_desc": "Designed to support developer workflows: triage quickly, confirm with manual review, and iterate with confidence.",
        "image": "/static/assets/img/image1.svg",
        "link": "#",
    }
    intro_three = {
         "title": "Fast feedback for every iteration",
         "desc": "Scan early and often — SCVGNN is built for quick checks during development, testing, and pre-deploy validation.",
         "sub_desc": "Keep a history of reports to compare results over time and ensure regressions don’t slip in.",
         "image": "/static/assets/img/image1.svg",
         "link": "#",
    }

    intro_four = {
          "title": "Reports that are easy to read",
          "desc": "A clean report view with a summary, detections table, and details section — built to help you take next steps quickly.",
          "sub_desc": "Confidence is not certainty. Treat results as guidance and validate findings with best-practice auditing.",
          "image": "/static/assets/img/image1.svg",
          "link": "#",
    }


class devs_data:
    developers = [
        {
            "name": "Hashim Sharafaddin",
            "job": 'Co-Founder & CEO',
            "facebook": "#",
            "twitter": "#",
            "github": "#",
        }

    ]


class articles_data:
    articles = [
        {
            "title": "What SCVGNN checks",
            "body": "Run an AI-assisted scan to surface suspicious patterns commonly associated with smart contract vulnerabilities.",
            "image": "/static/assets/img/project-images/app_icon.svg",
            "link": "#",
        },
        {
            "title": "How to interpret confidence",
            "body": "Higher confidence means a stronger signal — still verify manually and consider context, version, and design intent.",
            "image":  "/static/assets/img/project-images/app_icon.svg",
            "link": "#",

        },
        {
            "title": "Best practices after a scan",
            "body": "Use the report to prioritize: patch high-severity findings first, write tests, then rescan to confirm improvements.",
            "image":  "/static/assets/img/project-images/app_icon.png",
            "link": "#",
        },
        {
            "title": "Build a safer release process",
            "body": "Integrate scanning into your pipeline: pre-commit checks, CI validation, and post-fix verification for every change.",
            "image": "/static/assets/img/pages/overview.jpg",
            "link": "#",
        }
    ]
