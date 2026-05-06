import json


def main():
    workouts = load_workout_data("workouts.json")
    preferences = get_user_preferences()
    recommendation = recommend_workout(workouts, preferences)
    output = format_recommendation(recommendation, preferences)

    print()
    print(output)

    save = input("\nWould you like to save this recommendation? (y/n): ").strip().lower()
    if save == "y":
        save_recommendation(output)
        print("Recommendation saved to workout_plan.txt")


def load_workout_data(filename):
    with open(filename, "r") as file:
        return json.load(file)


def parse_list_input(user_input):
    return [item.strip().lower() for item in user_input.split(",") if item.strip()]


def get_user_preferences():
    print("Welcome to TrainAnywhere!")

    goal = input(
        "Choose your goal (fat loss, muscle gain, endurance, flexibility, mobility, stress relief, toning, full body fitness): "
    ).strip().lower()

    equipment = parse_list_input(
        input(
            "Choose your equipment, separated by commas if needed (none, dumbbells, kettlebell, resistance bands, yoga mat, jump rope, bench, full gym): "
        )
    )

    space = input(
        "Choose your space (very small, small, medium, large): "
    ).strip().lower()

    landscape = input(
        "Choose your environment (indoors, outdoors, beach, park, stairs, backyard, gym): "
    ).strip().lower()

    style = input(
        "Choose your workout style (strength training, cardio, circuit training, dance workout, tae bo, beach workout, mobility flow, stretching, low-impact workout, ect): "
    ).strip().lower()

    difficulty = input(
        "Choose your difficulty (beginner, intermediate, advanced): "
    ).strip().lower()

    return {
        "goal": goal,
        "equipment": equipment,
        "space": space,
        "landscape": landscape,
        "style": style,
        "difficulty": difficulty
    }


def get_space_rank(space):
    order = {
        "very small": 1,
        "small": 2,
        "medium": 3,
        "large": 4
    }
    return order.get(space, 0)


def space_is_compatible(user_space, item_spaces):
    user_rank = get_space_rank(user_space)
    for space in item_spaces:
        if get_space_rank(space) <= user_rank:
            return True
    return False


def score_item(item, preferences):
    score = 0

    matched_equipment = [eq for eq in preferences["equipment"] if eq in item["equipment"]]
    score += len(matched_equipment) * 2

    if preferences["goal"] in item["goals"]:
        score += 3

    if preferences["style"] in item["styles"]:
        score += 3

    if preferences["difficulty"] in item["difficulty"]:
        score += 2

    if preferences["landscape"] in item["landscape"]:
        score += 2

    if space_is_compatible(preferences["space"], item["space"]):
        score += 2

    return score


def filter_and_rank_items(items, preferences):
    ranked = []

    for item in items:
        score = score_item(item, preferences)

        # keep any item with a meaningful score
        if score >= 4:
            ranked.append((score, item))

    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return [item for score, item in ranked]


def recommend_workout(workouts, preferences):
    ranked_exercises = filter_and_rank_items(workouts["exercises"], preferences)
    ranked_sessions = filter_and_rank_items(workouts["sessions"], preferences)

    exercise_count = min(3 + len(preferences["equipment"]), 8)
    chosen_exercises = ranked_exercises[:exercise_count]
    chosen_session = ranked_sessions[0] if ranked_sessions else None

    return {
        "session": chosen_session,
        "exercises": chosen_exercises
    }


def format_recommendation(recommendation, preferences):
    lines = []

    if recommendation["session"]:
        lines.append(f"Workout Recommendation: {recommendation['session']['title']}")
    else:
        lines.append("Workout Recommendation: Custom Mixed Workout")

    lines.append("")
    lines.append("Matched for:")
    lines.append(f"Goal: {preferences['goal']}")
    lines.append(f"Equipment: {', '.join(preferences['equipment'])}")
    lines.append(f"Space: {preferences['space']}")
    lines.append(f"Environment: {preferences['landscape']}")
    lines.append(f"Style: {preferences['style']}")
    lines.append(f"Difficulty: {preferences['difficulty']}")
    lines.append("")

    if recommendation["session"]:
        lines.append("Suggested workout moves:")
        for move in recommendation["session"]["sample_moves"]:
            lines.append(f"- {move}")
        lines.append("")

    if recommendation["exercises"]:
        lines.append("Recommended exercises:")
        for exercise in recommendation["exercises"]:
            lines.append(f"- {exercise['name']} ({exercise['category']})")
    else:
        lines.append("No strong matches found yet.")
        lines.append("Generic recommendations:")
        lines.append("- Brisk walking or marching in place")
        lines.append("- Bodyweight squats")
        lines.append("- Push-ups or wall push-ups")
        lines.append("- Plank hold")
        lines.append("- Stretch flow")

    return "\n".join(lines)


def save_recommendation(text, filename="workout_plan.txt"):
    with open(filename, "w") as file:
        file.write(text)


if __name__ == "__main__":
    main()
