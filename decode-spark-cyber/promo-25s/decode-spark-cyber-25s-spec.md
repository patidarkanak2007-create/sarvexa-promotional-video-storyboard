# Decode Spark: Cyber Security promo, production spec

25.0 s · 1080 × 1920 (9:16) · 25 fps · 625 frames · -14 LUFS, peak below -1 dBFS

**Idea:** one field of dots runs through the whole film. An attack spreads through it, protection stops it, the dots build a shield, and at the end they become the star in the Decode Spark logo.

**Locked facts:** original value 70K · 90% OFF teaser · final price is never shown, spoken or calculated · only "naya batch" and "limited window".

## 1. Scene table

| Time | Picture and motion | On-screen text | Voice (female, Hinglish) |
|---|---|---|---|
| 0:00–0:01.5 | Text is already on frame 1. Orange spreads outward through the dots. Text shakes for 9 frames, then settles narrower. | ATTACK AAYEGA. | Attack aayega. |
| 0:01.5–0:03 | Hard text swap. From 0:02, cyan closes in from the edges and removes the orange. | ROKEGA KAUN? | Rokega kaun? |
| 0:03–0:07 | Dots fly into a shield, a light band passes over it. Second title at 0:05.7. | CYBER SECURITY → NAYA BATCH, Limited window | Decode Spark ka Cyber Security course. Naya batch. |
| 0:07–0:08.7 | A scan line runs down a log. One odd entry (03:14, new device, admin) gets an orange frame, the rest dims. | THREAT HUNTING | Threat hunting. |
| 0:08.7–0:10.35 | Six computers connect to a server. An orange packet hits the ring at 0:09.7 and breaks. | NETWORK DEFENSE, Blocked | Network defense. |
| 0:10.35–0:13 | Training lab terminal: two real firewall commands are typed, the firewall turns on. | HANDS-ON LABS | Aur hands-on labs. Sab kuch practical! |
| 0:13–0:14.4 | Price lands and holds. | Original value ₹70K | Original value sattar hazaar. |
| 0:14.4–0:15.1 | Line strikes through in 0.34 s, number greys out. Music drops away at 0:14.8. | ₹70K, struck through | (pause) |
| 0:15.1–0:16 | Stamp drops from 270% to 100% in 5 frames, tilted 5°. Screen shake, ring through the dots. | 90% OFF | Ninety percent off! |
| 0:16–0:18 | Masked price rises in. Four blanks light up one by one and are never filled. | Final price ₹ _ _ _ _ | (music) |
| 0:18–0:22 | Dots turn orange and form the star, the star lands in the logo. Tagline at 0:20. | Logo, DIGITAL DUNIYA KE RAKSHAK BANIYE | Decode Spark ke saath, digital duniya ke rakshak baniye. |
| 0:22–0:25 | Logo moves up. CYBER is typed into a comment box, contacts follow by 0:22.9 and hold. | See end card | Abhi comment kijiye, CYBER. |

## 2. Sound

### SFX cues (peak level before the effects bus, which sits at -4 dB)

| Time | Sound | Level |
|---|---|---|
| 0:00.12 | Low hit | -7 dB |
| 0:00.15 | Soft alert tone | -20 dB |
| 0:01.5 | Short riser ends on "Rokega" | -16 dB |
| 0:02.95 | Whoosh into the shield | -13 dB |
| 0:03.95 | Shield locks, soft thud | -13 dB |
| 0:07, 0:08.7, 0:10.35 | Whoosh on each cut | -13 / -14 / -14 dB |
| 0:07.95 | Alert: odd entry found | -14 dB |
| 0:09.66 | Impact: packet blocked | -9 dB |
| 0:10.5 and 0:11.2 | Key taps, two bursts | -25 dB |
| 0:13.02 | Thud under ₹70K | -9 dB |
| 0:14.4 | Slash on the strikethrough | -9 dB |
| 0:15.05 | Riser peaks before the stamp | -13 dB |
| 0:15.28 | Stamp: deep hit plus paper impact | -4 / -8 dB |
| 0:16.16 on | Four ticks, one per blank | -15 dB |
| 0:17.85 | Whoosh as dots gather | -14 dB |
| 0:19.3 | Logo chime | -10 dB |
| 0:22.2 | Five key taps for CYBER | -19 dB |
| 0:22.72 | Send pop | -12 dB |

### Music and ducking

- Track: Mixkit 136, about 144 BPM, driving electronic. A beat lands on 0:13.0.
- Under voice, music drops 10 dB: starts about 0.2 s before the word, comes back over about 0.3 s. Measured gap: voice is 10–13 dB above music.
- **0:14.8–0:15.08:** music drops 22 dB so the stamp hits in near silence. It returns with the hit.
- Last 0.9 s: music fades out.

### Caption rules

1. If the title already says the spoken words, no caption. That keeps the frame clean.
2. Captions sit in one place: centred, 1424 px from the top, 56 px, at most 2 lines.
3. Words not yet spoken are at 45% opacity. Each turns white when spoken.
4. Only key words turn cyan (#36E3FF) and bold: **Cyber Security**, **practical**. At most two per caption.
5. Orange is only for danger and the logo star, never for captions.
6. Hindi is written in English letters. No emoji, no boxes behind captions.
7. No caption on the price scene or the end card.

## 3. Type, colour and end card

| Item | Value |
|---|---|
| Background | #070A0F to #0E1A2B |
| Accent | gradient #36E3FF to #1F6BFF |
| Text / muted | #F2F7FC / #8FA6BF |
| Danger | #FF7A1A |
| Titles | Archivo 850, capitals, width animates from 125% to 82–96% |
| Terminal and log | JetBrains Mono 500 |
| Safe area | Text stays between 220 and 1500 px from the top, 70 px side margins |

| End card item | From top | Size |
|---|---|---|
| Logo on white plate, 620 × 372 | 270 px | unchanged logo artwork |
| Comment box with CYBER | 722 px | 112 px |
| 7415525567 | 978 px | 146 px |
| decodespark.in | 1172 px | 84 px |
| decodespark77@gmail.com | 1296 px | 58 px |

The bottom 500 px stays empty for the Instagram caption and buttons.

## 4. Preview

`decode-spark-cyber-25s-preview.html` is one file with fonts and logo built in. Open it in any browser. Space plays or pauses, the slider jumps to any moment. It has no sound; the MP4 does.
