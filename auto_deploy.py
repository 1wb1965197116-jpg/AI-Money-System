"""
AI Money System deployment helper.

This project contains placeholder code and must not deploy automatically.
Deployment is deliberately disabled until a human has reviewed the generated files,
configured private credentials, and explicitly opted in.
"""
import os
import sys

def main():
    if "--approve" not in sys.argv or os.getenv("ALLOW_AUTODEPLOY") != "true":
        raise SystemExit(
            "Deployment blocked. Review the complete project first, then pass --approve "
            "and set ALLOW_AUTODEPLOY=true in a trusted environment."
        )
    raise SystemExit(
        "Deployment is not implemented safely yet. Use the reviewed GitHub/Render "
        "workflow; do not push this prototype with git add ."
    )

if __name__ == "__main__":
    main()
