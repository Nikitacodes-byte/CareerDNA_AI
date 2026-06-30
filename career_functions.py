import random

def career_score():
    return random.randint(75, 98)


def technology():
    return [
        "Software Developer",
        "AI Engineer",
        "Cybersecurity Analyst",
        "Web Developer",
        "App Developer",
        "Data Scientist"
    ]


def creativity():
    return [
        "Graphic Designer",
        "UI/UX Designer",
        "Video Editor",
        "Animator",
        "Content Creator",
        "Creative Writer"
    ]


def business():
    return [
        "Business Analyst",
        "Entrepreneur",
        "Marketing Manager",
        "Financial Analyst",
        "Project Manager"
    ]


def healthcare():
    return [
        "Doctor",
        "Nurse",
        "Physiotherapist",
        "Healthcare Assistant"
    ]


def food_and_hospitality():
    return [
        "Chef",
        "Hotel Manager",
        "Restaurant Owner",
        "Food Blogger"
    ]


def teaching_and_education():
    return [
        "Teacher",
        "Online Tutor",
        "Education Counselor"
    ]


def gaming():
    return [
        "Game Developer",
        "Game Tester",
        "Esports Player",
        "Gaming Streamer"
    ]


def sports_and_fitness():
    return [
        "Fitness Trainer",
        "Sports Coach",
        "Athlete"
    ]


def fashion_and_beauty():
    return [
        "Fashion Designer",
        "Makeup Artist",
        "Beauty Influencer"
    ]


def agriculture_and_environment():
    return [
        "Agricultural Scientist",
        "Environmentalist",
        "Organic Farming Entrepreneur"
    ]


def social_media_and_content_creation():
    return [
        "YouTuber",
        "Influencer",
        "Social Media Manager",
        "Content Creator"
    ]


def music_and_entertainment():
    return [
        "Singer",
        "Music Producer",
        "Actor",
        "Entertainer"
    ]


def helping_people():
    return [
        "Counselor",
        "NGO Worker",
        "Social Worker"
    ]


def hidden_talent(hobby):

    hobby = hobby.lower()

    if hobby == "coding":
        return "Programming Talent"

    elif hobby == "drawing":
        return "Creative Talent"

    elif hobby == "editing":
        return "Content Creation Talent"

    elif hobby == "teaching":
        return "Teaching Talent"

    elif hobby == "gaming":
        return "Gaming Talent"

    else:
        return "Unique Talent Detected"


def roadmap():
    return [
        "Learn the basics",
        "Practice regularly",
        "Build projects",
        "Create portfolio",
        "Apply for internships/jobs"
    ]