# tone_tracker.py
import matplotlib.pyplot as plt

tone_counts = {"formal": 0, "casual": 0, "apologetic": 0, "persuasive": 0}

def update_tone_count(tone):
    if tone in tone_counts:
        tone_counts[tone] += 1

def visualize_tone_usage():
    tones = list(tone_counts.keys())
    counts = list(tone_counts.values())

    plt.figure(figsize=(8, 5))
    plt.bar(tones, counts, color='skyblue')
    plt.title("Tone Distribution in Generated Emails")
    plt.xlabel("Tone")
    plt.ylabel("Frequency")
    plt.savefig("tone_distribution.png")
    plt.close()
    return "tone_distribution.png"
