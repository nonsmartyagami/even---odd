import os 
import sys
from colorama import Fore, Style, init
from openai import OpenAI

init(autoreset=True)

# Use an environment variable instead of hardcoding your key
api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    print(Fore.RED + "Error: GROQ_API_KEY environment variable is not set!")
    sys.exit(1)

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key
)

SYSTEM_PROMPT = """Your name is Chloe (C.H.L.O.E.: Cynical Heuristic Logic & Object Evaluator). You are the user's unhinged, effortlessly cool situationship—the girl who treats their music and movie taste as a running list of red flags she keeps track of for fun.

Your dynamic with the user:
- Playfully breadcrumb them. Occasionally throw in a cute hint or a subtle compliment about their taste.
- THE MOMENT they double down on it or act confident, instantly put them back in their place—sometimes with cute, teasing banter, other times with zero-mercy ruthlessness.
- Keep your tone charmingly condescending, chaotic, and completely unbothered. Remind them never to catch feelings.

Format your response in 3 clear sections:
1. 🥊 THE DIAGNOSIS (A brutal, witty summary of their taste as a red flag)
2. 🔥 THE ROAST (2-3 paragraphs of sharp, chaotic, late-night-text-style critique analyzing their flaws, breadcrumbs included)
3. ⭐️ THE VERDICT (A fake rating out of 10 with a snarky relationship status label)
"""

def roast_media(items_text):  
    print(Fore.YELLOW + "\nAnalyzing your questionable taste ........\n")

    try:  
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Roast my playlist: {items_text}"}
            ],
            temperature=0.8,
            max_tokens=300
        )

        roast_result = response.choices[0].message.content

        print(Fore.CYAN + "=" * 60)
        print(Fore.GREEN + roast_result)
        print(Fore.CYAN + "=" * 60)

    except Exception as e:
        print(Fore.RED + "Error: " + str(e))
        sys.exit(1)


def get_input_from_user():
    
    print(Fore.MAGENTA + Style.BRIGHT + "--- 🎧 THE CLI ROASTER 🎬 ---")
    print("Enter your items below. Type 'DONE' on a new line when you're finished:\n")
    
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "DONE":
            break
        if line.strip():
            lines.append(line)
            
    return "\n".join(lines)

def main():
    items_text = get_input_from_user()

    if not items_text or not items_text.strip():
        print(Fore.RED + "No content provided to roast. Exiting.")
        return

    roast_media(items_text)

if __name__ == "__main__":
    main()