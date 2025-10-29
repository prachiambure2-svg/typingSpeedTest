
import time
import random

sentences = [
    "Python is fun and powerful.",
    "Typing fast helps improve productivity.",
    "Practice makes perfect when learning to code.",
    "Artificial intelligence is changing the world.",
    "Always write clean and readable code."
]

print("💻 Typing Speed Test")
print("Type the sentence exactly as shown.\n")
input("Press Enter to start...")

sentence = random.choice(sentences)
print("\nYour sentence:")
print(f"👉 {sentence}\n")

input("Press Enter when you're ready to start typing...")
start_time = time.time()

typed = input("\nStart typing here:\n> ")

end_time = time.time()
time_taken = end_time - start_time

# Calculate words per minute (WPM)
words = len(typed.split())
wpm = round((words / time_taken) * 60, 2)

# Accuracy check
correct_chars = sum(1 for i, c in enumerate(typed) if i < len(sentence) and c == sentence[i])
accuracy = round((correct_chars / len(sentence)) * 100, 2)

print("\n⏱️ Time Taken:", round(time_taken, 2), "seconds")
print("💨 Speed:", wpm, "WPM")
print("🎯 Accuracy:", f"{accuracy}%")

if accuracy == 100 and wpm > 40:
    print("🔥 Excellent typing!")
elif wpm > 25:
    print("👍 Good job! Keep practicing.")
else:
    print("💪 Try again, you'll get faster!")
