# Pokemon ETB Sales Analysis

## Dataset

The dataset is pokemon_sales.csv which has 60 rows of sales from my card shop selling Pokemon Elite Trainer Boxes. Columns are date, product, category, price, and quantity. I made the data myself based on what I actually see these going for, usually $20 to $65 depending on the set. It covers about 2 months from November 2025 to early January 2026.

## Findings

After cleaning I ended up with 58 rows. Two had missing prices that I dropped, and a few product names had weird casing or extra spaces I had to fix before grouping.

The 151 ETB made the most money at around $498, followed by Stellar Crown at $433 and Twilight Masquerade at $342. Not surprising, 151 ETBs are still hyped and people pay basically whatever for them.

Grouped by category, Scarlet and Violet sets pulled in over $2000 compared to $1579 for Sword and Shield and $141 for special sets. That lines up with the Pareto idea where most of the revenue comes from a small chunk of products. The week of Dec 8 had the highest revenue at $733 which makes sense cause its right before Christmas.

## Limitations

60 rows over 2 months is pretty small, a full year would show seasonal stuff way better. Some products only sold once or twice so those numbers arent super reliable. Also I dont have cost data so revenue isnt the same as profit. Adding cost would tell me which ETBs actually make the most money instead of just the highest revenue.
