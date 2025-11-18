# LiveKit Interruption Handler (Assignment)

## Overview
This module extends the LiveKit Agent behavior **without modifying the core SDK**.
It filters out filler words while the agent is speaking and detects real
interruptions like "stop", "wait", and "no" in real time.

## Key Features
- Ignores fillers: "uh", "umm", "hmm", "haan"
- Detects real user commands
- Works as an extension layer above LiveKit VAD and ASR
- Keeps the system language-agnostic and scalable

## How It Works
1. LiveKit generates ASR transcript text.
2. That text is passed to `classify_user_input()`.
3. Logic:
   - If the text contains **only filler words**, the interruption is ignored.
   - If the text contains **valid interruption commands**, the agent TTS is stopped.
   - Otherwise, it's treated as normal speech.
4. This approach does **not** change LiveKit's core VAD logic.

## Example Behavior
Input: "umm" → ignored (filler)  
Input: "uh hmm" → ignored (filler)  
Input: "wait stop" → valid interruption  
Input: "umm okay stop" → valid interruption  
Input: "stop speaking" → valid interruption  

## Integration Notes
- This file would be plugged into the LiveKit event loop where transcript events arrive.
- When an interruption event is detected, the agent’s TTS is paused or stopped.
- This keeps the system responsive and natural during real conversations.

## Testing
Run `interrupt_handler.py` to see sample logs simulating how different inputs are classified.
