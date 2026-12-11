import os
entry = """Wild Bergamot, Home-Bottled

An original inspired-by recipe echoing Sauvage's fresh, spicy structure — not Dior's formula.

Make 10 ml at about 15% (EDP strength): 1.5 ml concentrate plus 8.5 ml perfumer's alcohol. For the concentrate, count drops (20 ≈ 1 ml): FCF (low-phototoxicity) Calabrian bergamot 12, ambroxan 10% solution 8, lavender 4, vanilla absolute 3, Sichuan pepper 2, star anise 1.

Add base first (vanilla, ambroxan), then heart (lavender, pepper, anise), bergamot last. Swirl, add half the alcohol, swirl again, then the rest. Seal, macerate 14 days in darkness, shaking daily for week one; rest 48 hours before use. For 10% freshness use 1 ml concentrate + 9 ml alcohol; for 20%, 2 ml + 8 ml.

Safety: patch-test 24 hours; avoid eyes and broken skin, stop if irritated. Ethanol is flammable — mix ventilated, away from flames. Store cool, dark, upright, away from children."""
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(entry)
print(entry)
