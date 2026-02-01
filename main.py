# main.py

from attack_engine.payloads import get_payloads
from learning_engine.qlearning import QLearningAgent

def main():
    print("[+] ALVDS starting...")
    agent = QLearningAgent()
    print("[+] Learning engine initialized")
    payloads = get_payloads()
    print(f"[+] Loaded payload templates: {len(payloads)}")

if __name__ == "__main__":
    main()