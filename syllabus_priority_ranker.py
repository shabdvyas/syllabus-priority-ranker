"""Syllabus priority ranker - what to study first with limited days.

Scores every chapter by exam weight, current weakness, days since
revision and difficulty, then packs the ranked chapters into a
realistic day-by-day plan that fits the hours actually available.
"""
# chapter: (subject, exam_weight_marks, current_score%, difficulty 1-5,
#           days_since_revision, hours_needed)
CHAPTERS = {
    "Trigonometry": ("Maths", 12, 55, 4, 9, 3.0),
    "Quadratic Equations": ("Maths", 10, 80, 3, 2, 1.5),
    "Statistics": ("Maths", 6, 90, 2, 4, 1.0),
    "Light": ("Science", 10, 60, 4, 7, 2.5),
    "Electricity": ("Science", 10, 75, 3, 1, 2.0),
    "Chemical Reactions": ("Science", 8, 70, 3, 5, 1.5),
    "Life Processes": ("Science", 8, 92, 2, 6, 1.0),
    "Grammar": ("English", 10, 68, 3, 3, 2.0),
    "Writing Skills": ("English", 10, 65, 2, 8, 1.5),
    "History - Nationalism": ("Social Science", 8, 72, 2, 10, 1.5),
    "Geography - Resources": ("Social Science", 6, 88, 1, 6, 0.5),
    "Map Skills": ("Social Science", 4, 45, 2, 12, 1.0),
}
DAYS_LEFT = 6
HOURS_PER_DAY = 4.0


def priority(chapter, data):
    subject, weight, score, difficulty, stale, hours = data
    weakness = (100 - score) / 100
    marks_at_risk = weight * weakness
    staleness_boost = 1 + min(stale, 14) / 28        # up to +50%
    return marks_at_risk * staleness_boost / hours   # marks saved per hour


def ranked_chapters():
    rows = [(priority(name, data), name, data)
            for name, data in CHAPTERS.items()]
    return sorted(rows, reverse=True)


def build_plan(ranked, days=DAYS_LEFT, hours_per_day=HOURS_PER_DAY):
    plan, day, remaining = [], 1, hours_per_day
    today = []
    for _, name, data in ranked:
        hours = data[5]
        if hours > remaining and today:
            plan.append((day, today))
            day += 1
            if day > days:
                return plan, name
            today, remaining = [], hours_per_day
        today.append((name, hours))
        remaining -= hours
    if today and day <= days:
        plan.append((day, today))
    return plan, None


def main():
    ranked = ranked_chapters()
    print("=== Syllabus Priority Ranker ===")
    print(f"{DAYS_LEFT} days left, {HOURS_PER_DAY} study hours/day "
          f"= {DAYS_LEFT * HOURS_PER_DAY:.0f} hours total")
    total_needed = sum(d[5] for d in CHAPTERS.values())
    print(f"All chapters need {total_needed:.1f} hours - "
          f"{'fits!' if total_needed <= DAYS_LEFT * HOURS_PER_DAY else 'must prioritise'}")
    print("\nPriority ranking (marks saved per study hour):")
    for score, name, (subject, weight, current, diff, stale, hours) in ranked:
        print(f"  {score:4.2f}  {name:26s} {subject:15s} "
              f"weight={weight} now={current}% stale={stale}d "
              f"needs={hours}h")
    plan, dropped = build_plan(ranked)
    print("\nDay-by-day plan:")
    for day, items in plan:
        total = sum(h for _, h in items)
        label = ", ".join(f"{n} ({h}h)" for n, h in items)
        print(f"  Day {day}: {label}  [{total:.1f}h]")
    if dropped:
        print(f"\nWarning: ran out of days before '{dropped}'.")
    at_risk = sum(d[1] * (100 - d[2]) / 100 for d in CHAPTERS.values())
    print(f"\nTotal marks currently at risk: {at_risk:.0f}. "
          "Studying in this order protects the most marks first.")


if __name__ == "__main__":
    main()
