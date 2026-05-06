from project import (
    parse_list_input,
    space_is_compatible,
    score_item,
    filter_and_rank_items,
    recommend_workout,
    format_recommendation,
)


sample_exercises = [
    {
        "name": "Jump Rope Intervals",
        "equipment": ["jump rope"],
        "space": ["small", "medium", "large"],
        "landscape": ["indoors", "outdoors", "gym"],
        "goals": ["fat loss", "endurance"],
        "styles": ["cardio", "hiit"],
        "difficulty": ["beginner", "intermediate", "advanced"],
        "category": "cardio",
    },
    {
        "name": "Kettlebell Swings",
        "equipment": ["kettlebell"],
        "space": ["small", "medium", "large"],
        "landscape": ["indoors", "outdoors", "gym"],
        "goals": ["fat loss", "endurance", "full body fitness"],
        "styles": ["strength training", "circuit training", "hiit"],
        "difficulty": ["intermediate", "advanced"],
        "category": "full body",
    },
    {
        "name": "Band Rows",
        "equipment": ["resistance bands"],
        "space": ["very small", "small", "medium"],
        "landscape": ["indoors", "outdoors"],
        "goals": ["muscle gain", "toning"],
        "styles": ["strength training", "circuit training"],
        "difficulty": ["beginner", "intermediate"],
        "category": "upper body",
    },
]

sample_sessions = [
    {
        "title": "Mixed Equipment Cardio Builder",
        "equipment": ["jump rope", "kettlebell", "none"],
        "space": ["medium", "large"],
        "landscape": ["indoors", "outdoors", "gym"],
        "goals": ["fat loss", "endurance"],
        "styles": ["cardio", "hiit"],
        "difficulty": ["beginner", "intermediate", "advanced"],
        "sample_moves": [
            "jump rope intervals",
            "kettlebell swings",
            "high knees",
            "mountain climbers",
        ],
    },
    {
        "title": "Resistance Band Full Body Circuit",
        "equipment": ["resistance bands"],
        "space": ["small", "medium"],
        "landscape": ["indoors", "outdoors"],
        "goals": ["toning", "muscle gain", "full body fitness"],
        "styles": ["strength training", "circuit training"],
        "difficulty": ["beginner", "intermediate"],
        "sample_moves": [
            "band squats",
            "band rows",
            "band chest press",
        ],
    },
]


def test_parse_list_input():
    assert parse_list_input("jump rope, kettlebell") == ["jump rope", "kettlebell"]
    assert parse_list_input("none") == ["none"]


def test_space_is_compatible():
    assert space_is_compatible("large", ["small"]) is True
    assert space_is_compatible("medium", ["very small", "small"]) is True
    assert space_is_compatible("small", ["medium", "large"]) is False


def test_score_item():
    preferences = {
        "goal": "fat loss",
        "equipment": ["jump rope", "kettlebell"],
        "space": "medium",
        "landscape": "indoors",
        "style": "cardio",
        "difficulty": "intermediate",
    }

    score = score_item(sample_exercises[0], preferences)
    assert score > 0


def test_filter_and_rank_items():
    preferences = {
        "goal": "fat loss",
        "equipment": ["jump rope", "kettlebell"],
        "space": "medium",
        "landscape": "indoors",
        "style": "cardio",
        "difficulty": "intermediate",
    }

    ranked = filter_and_rank_items(sample_exercises, preferences)
    assert len(ranked) >= 1
    assert ranked[0]["name"] == "Jump Rope Intervals"


def test_recommend_workout():
    preferences = {
        "goal": "fat loss",
        "equipment": ["jump rope", "kettlebell"],
        "space": "medium",
        "landscape": "indoors",
        "style": "cardio",
        "difficulty": "intermediate",
    }

    workouts = {
        "exercises": sample_exercises,
        "sessions": sample_sessions,
    }

    recommendation = recommend_workout(workouts, preferences)

    assert recommendation["session"] is not None
    assert recommendation["session"]["title"] == "Mixed Equipment Cardio Builder"
    assert len(recommendation["exercises"]) >= 1


def test_format_recommendation():
    preferences = {
        "goal": "fat loss",
        "equipment": ["jump rope", "kettlebell"],
        "space": "medium",
        "landscape": "indoors",
        "style": "cardio",
        "difficulty": "intermediate",
    }

    workouts = {
        "exercises": sample_exercises,
        "sessions": sample_sessions,
    }

    recommendation = recommend_workout(workouts, preferences)
    output = format_recommendation(recommendation, preferences)

    assert "Workout Recommendation" in output
    assert "Goal: fat loss" in output
    assert "Equipment: jump rope, kettlebell" in output
