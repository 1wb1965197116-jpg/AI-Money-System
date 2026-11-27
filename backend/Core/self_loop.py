"""
The former autonomous self-loop continuously generated placeholder projects,
pushed them to GitHub, and triggered Render deployments without review.
That behavior is disabled.
"""

def start_self_loop():
    raise RuntimeError(
        "Unattended self-deployment is disabled. Build one project at a time "
        "and obtain explicit approval before any GitHub push or Render deployment."
    )

if __name__ == "__main__":
    print("AI Money System: automatic generation and deployment are disabled.")
