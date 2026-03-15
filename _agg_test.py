"""Worst-case bias test: AMBIGUOUS (neutral) face + acoustically 'engaged' voice + clearly SAD words.
Does aggregation catch the sadness from the transcript, or do neutral frames + 'engaged' voice inflate it?"""
import sys
from app.groq_api import aggregate_qol

def neutral_frame(t):
    z = lambda v: {"score": v, "confidence": 0.6}
    return {
        "timestamp_seconds": t,
        "ai_scores": {
            "positive_affect": z(0.35), "neutral_affect": z(0.55), "negative_affect": z(0.2),
            "distress_indicators": z(0.1), "eye_contact": z(0.5), "engagement": z(0.45),
            "withdrawal_indicators": z(0.3), "facial_expressiveness": z(0.3),
            "face_visibility": z(0.7),
            "overall_observed_mood": "neutral",
            "summary": "Neutral, composed face, limited expression.",
        },
    }

frames = [neutral_frame(t) for t in (0, 5, 10, 15)]

audio = {
    "client_speech": ("I don't want to do anything today. I feel tired. I don't really want to "
                      "talk right now. Everything feels like too much. I just want to be left alone."),
    "voice_sentiment": "engaged",        # the MISLEADING acoustic label
    "voice_engagement_score": 0.67,
    "voice_emotional_tone": "calm",
    "speaker_segments": [{"id": "patient"}],
}

engine = sys.argv[1] if len(sys.argv) > 1 else "groq"
r = aggregate_qol(frames, audio_data=audio, engine=engine)
print(f"\n=== AGGREGATION ({engine}) ===")
print(f"  QoL = {r['qol_score']}  [{r['qol_label']}]")
print(f"  {r['trend_summary']}")
