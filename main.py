import argparse
from provider import chat

def agent(role,task,context=""):
    return chat([{"role":"user","content":f"Task:\n{task}\n\nPrevious work:\n{context or '(none)'}"}],role,0.35)

def main():
    p=argparse.ArgumentParser(); p.add_argument("task",nargs="*"); a=p.parse_args()
    task=" ".join(a.task).strip() or input("Describe the task: ").strip()
    if not task: raise SystemExit("Task is required.")
    try:
        plan=agent("You are a project planner. Produce ordered steps, assumptions and deliverables.",task)
        critique=agent("You are a skeptical reviewer. Identify missing steps, risks and vague assumptions.",task,plan)
        final=agent("You are the lead coordinator. Produce an actionable plan with phases, deliverables, dependencies, risks and definition of done.",task,"PLAN:\n"+plan+"\n\nCRITIQUE:\n"+critique)
        print("\n=== PLANNER ===\n"+plan+"\n\n=== CRITIC ===\n"+critique+"\n\n=== FINAL PLAN ===\n"+final)
    except RuntimeError as e: raise SystemExit(str(e))
if __name__=="__main__": main()
