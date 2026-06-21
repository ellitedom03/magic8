#!/usr/bin/env python3
"""Magic8 — Magic 8-ball. HamdenTwins Digital. MIT."""
import sys, random, argparse
V="1.0.0"
ANSWERS = ["Yes","No","Maybe","Ask again","Definitely","Doubtful","Signs point to yes","Very likely","Don't count on it","Absolutely","Cannot predict now","Outlook good"]
def main():
    p = argparse.ArgumentParser(description=f"Magic8 v{V}")
    p.add_argument("question",nargs="*",help="Your question")
    a = p.parse_args()
    q = " ".join(a.question) if a.question else "your question"
    print(f"  Q: {q}")
    print(f"  A: {random.choice(ANSWERS)}")
