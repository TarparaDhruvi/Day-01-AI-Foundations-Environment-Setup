# # ai_learning_dashboard.py
# # Day 01 Mini Project — 150-Day Journey Tracker

# TOTAL_DAYS = 150

# PHASES = {
#     "Phase 0  - Setup & Foundations":       (1,   7),
#     "Phase 1  - Python for Data Science":   (8,   21),
#     "Phase 2  - Mathematics for AI":        (22,  35),
#     "Phase 3  - SQL for Data Science":      (36,  45),
#     "Phase 4  - Data Analysis":             (46,  65),
#     "Phase 5  - Machine Learning":          (66,  90),
#     "Phase 6  - Deep Learning":             (91,  105),
#     "Phase 7  - MLOps & Deployment":        (106, 115),
#     "Phase 8  - Generative AI":             (116, 130),
#     "Phase 9  - AI Agents":                 (131, 140),
#     "Phase 10 - Advanced AI Systems":       (141, 147),
#     "Phase 11 - Capstone Projects":         (148, 150),
# }

# def get_progress_bar(current, total, width=20):
#     filled = int((current / total) * width)
#     bar = "█" * filled + "░" * (width - filled)
#     pct = (current / total) * 100
#     return f"[{bar}] {pct:.1f}%"

# def get_current_phase(day):
#     for phase, (start, end) in PHASES.items():
#         if start <= day <= end:
#             return phase
#     return "Unknown"

# def display_dashboard(current_day):
#     print("\n" + "🧠 AI & DATA SCIENCE MASTERY DASHBOARD".center(60, "="))
#     print(f"\n  📅 Current Day  : {current_day} / {TOTAL_DAYS}")
#     print(f"  📍 Current Phase: {get_current_phase(current_day)}")
#     print(f"  🚀 Overall      : {get_progress_bar(current_day, TOTAL_DAYS)}")

#     days_remaining = TOTAL_DAYS - current_day
#     print(f"  ⏳ Days Remaining: {days_remaining}")

#     print("\n" + "  PHASE OVERVIEW".center(60, "-"))
#     for phase, (start, end) in PHASES.items():
#         phase_days = end - start + 1
#         if current_day > end:
#             status  = "✅ Complete"
#             progress = phase_days
#         elif current_day >= start:
#             status  = "🔵 Active  "
#             progress = current_day - start + 1
#         else:
#             status  = "⏳ Pending "
#             progress = 0
#         bar = get_progress_bar(progress, phase_days, width=10)
#         print(f"  {status} | {phase:<38} {bar}")

#     print("\n" + "=" * 60)
#     print("  💡 Keep going. Every day compounds.")
#     print("=" * 60 + "\n")

# current_day = int(input("Enter today's day number (1–150): ") or 1)
# display_dashboard(current_day)



from datetime import date, timedelta

today = date.today()
days_remaining = 150 - 1
completion_date = today + timedelta(days=days_remaining)
print(f"  🏁 Est. Completion: {completion_date.strftime('%B %d, %Y')}")