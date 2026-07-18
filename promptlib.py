#!/usr/bin/env python3
"""
promptlib.py — a tiny library + picker for copy-paste LLM prompts.

Bundles 24 battle-tested prompt templates across coding, writing, analysis,
and life. Pick one, fill the {placeholder}, copy to your LLM.

Usage:
  python3 promptlib.py list                 # list all prompts
  python3 promptlib.py show summarize       # print a prompt (with markers)
  python3 promptlib.py get explain CODE=... # print filled prompt
  python3 promptlib.py random               # surprise

Stdlib only.
"""
import argparse, random, sys

PROMPTS = {
 "summarize": ("Summarize the following text in 5 bullet points. Be concise, no preamble.\n\n{TEXT}"),
 "explain": ("Explain {TOPIC} to a smart beginner in plain English. Use one analogy. Keep it under 150 words.\n\nIf code helps, include a tiny example."),
 "debug": ("This code is broken:\n```{CODE}```\n\nSymptom: {SYMPTOM}\n\nFind the bug, explain why it happens, and give the minimal fix. Do not rewrite the whole thing."),
 "review": ("Review this code for real, exploitable issues only (security + correctness). For each: file/line, class, exploit scenario, fix.\n```{CODE}```"),
 "translate": ("Translate the following into {LANG}, preserving tone. Only output the translation.\n\n{TEXT}"),
 "refactor": ("Refactor this for readability without changing behavior:\n```{CODE}```\n\nShow the result and list what you changed."),
 "test": ("Write a failing test for this requirement, then the minimal code to pass it (TDD).\nRequirement: {REQ}\nCode under test:\n```{CODE}```"),
 "sql": ("Given this schema:\n{SCHEMA}\n\nWrite a SQL query for: {ASK}\nOnly output the query with a one-line comment."),
 "regex": ("Write a regex for: {ASK}. Explain each part. Include 2 matching and 2 non-matching examples."),
 "naming": ("Suggest 10 clear, conventional names for a variable/function that: {MEANING}. Prefer boring over clever."),
 "comment": ("Write line-level comments explaining this code for a junior:\n```{CODE}```"),
 "docstring": ("Write a docstring (purpose, args, returns, raises) for:\n```{CODE}```"),
 "api": ("Design a minimal REST API for: {DOMAIN}. List endpoints (method, path, request, response) as a table."),
 "cli": ("Design a sensible CLI for {TOOL}. List flags, args, and 3 example invocations."),
 "email": ("Write a concise, professional email to {WHO} about {TOPIC}. State the ask in the first sentence."),
 "tweet": ("Write a punchy tweet (<=280 chars) about {TOPIC}. One hook, no hashtag spam."),
 "title": ("Give 10 title options for: {SUBJECT}. Mix SEO-friendly and curiosity-driven."),
 "meeting": ("Summarize this transcript into: Decisions, Action items (owner + due), Open questions.\n\n{TRANSCRIPT}"),
 "learn": ("I want to learn {TOPIC} in 2 weeks. Give a day-by-day plan with free resources. Assume no prior background."),
 "interview": ("Act as a senior interviewer. Ask me 5 progressive technical questions about {TOPIC}. Wait for my answers, then give feedback."),
 "budget": ("Given monthly income {INC} and these expenses:\n{EXP}\n\nSuggest a simple budget with a savings plan. Be specific."),
 "recipe": ("Given I have: {INGREDS}. Suggest 3 recipes, with steps, that use mostly what I have."),
 "workout": ("Design a 30-min bodyweight workout for {GOAL}. No equipment. Show exercises + reps + rest."),
 "decide": ("Pros/cons of: {CHOICE}. Then a recommendation with one deciding factor."),
 "plan": ("Break this goal into 5 concrete steps with a realistic timeline:\n{GOAL}"),
}

def show(name):
    tpl = PROMPTS.get(name)
    if not tpl:
        print(f"unknown prompt: {name}"); sys.exit(1)
    print(f"### {name}\n")
    print(tpl)

def get(name, kv):
    tpl = PROMPTS.get(name)
    if not tpl:
        print(f"unknown prompt: {name}"); sys.exit(1)
    for k, v in kv.items():
        tpl = tpl.replace("{" + k + "}", v)
    # leftover placeholders -> mark
    import re
    tpl = re.sub(r"\{([A-Z]+)\}", r"<\1>", tpl)
    print(tpl)

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("list")
    s = sub.add_parser("show"); s.add_argument("name")
    g = sub.add_parser("get"); g.add_argument("name"); g.add_argument("kv", nargs="*", help="KEY=VALUE pairs")
    sub.add_parser("random")
    args = ap.parse_args()
    if args.cmd == "list":
        for i, n in enumerate(PROMPTS, 1):
            print(f"{i:2}. {n}")
        print(f"\n{len(PROMPTS)} prompts. Use: python3 promptlib.py show <name>")
    elif args.cmd == "show":
        show(args.name)
    elif args.cmd == "get":
        kv = {}
        for pair in args.kv:
            if "=" in pair:
                k, v = pair.split("=", 1); kv[k] = v
        get(args.name, kv)
    elif args.cmd == "random":
        n = random.choice(list(PROMPTS))
        print(f"### {n}\n"); print(PROMPTS[n])
    else:
        ap.print_help()

if __name__ == "__main__":
    main()
