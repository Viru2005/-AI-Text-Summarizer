
from summarizer import summarize_text

# Five sample documents for evaluation
test_cases = [
    {
        "topic": "Artificial Intelligence",
        "text": """
        Artificial Intelligence is a field of computer science
        that develops machines capable of performing tasks
        requiring human intelligence. AI is used in healthcare,
        education, banking and transportation. Machine learning
        enables systems to learn from data, while deep learning
        uses neural networks to identify complex patterns.
        AI helps doctors analyze medical images and supports
        personalized education for students.
        """
    },
    {
        "topic": "Climate Change",
        "text": """
        Climate change refers to long-term changes in Earth's
        temperature and weather patterns. Human activities,
        particularly burning fossil fuels, increase greenhouse
        gases in the atmosphere. These gases trap heat and
        contribute to global warming. Climate change can cause
        rising sea levels, extreme weather events and changes
        in ecosystems. Renewable energy and energy efficiency
        can help reduce greenhouse gas emissions.
        """
    },
    {
        "topic": "Machine Learning",
        "text": """
        Machine learning is a branch of artificial intelligence
        that allows computers to learn patterns from data.
        It is commonly divided into supervised learning,
        unsupervised learning and reinforcement learning.
        Supervised learning uses labeled data, while
        unsupervised learning identifies patterns in unlabeled
        data. Machine learning is used in fraud detection,
        recommendation systems and image recognition.
        """
    },
    {
        "topic": "Renewable Energy",
        "text": """
        Renewable energy comes from natural sources that
        are replenished over time. Solar, wind, hydropower
        and geothermal energy are common renewable sources.
        Unlike fossil fuels, renewable energy generally
        produces lower greenhouse gas emissions during
        operation. Governments and businesses are investing
        in renewable energy to support sustainable development
        and reduce dependence on fossil fuels.
        """
    },
    {
        "topic": "Cybersecurity",
        "text": """
        Cybersecurity involves protecting computers,
        networks and digital information from unauthorized
        access and cyberattacks. Common threats include
        phishing, malware, ransomware and password attacks.
        Organizations use firewalls, encryption, antivirus
        software and multi-factor authentication to protect
        their systems. Employee awareness and regular
        software updates are also important for improving
        cybersecurity.
        """
    }
]


def run_evaluation():
    results = []

    for case in test_cases:
        print("\n" + "=" * 60)
        print("TOPIC:", case["topic"])

        summary = summarize_text(
            case["text"],
            max_length=100,
            min_length=30
        )

        print("\nGENERATED SUMMARY:")
        print(summary)

        results.append({
            "topic": case["topic"],
            "summary": summary
        })

    return results


if __name__ == "__main__":
    evaluation_results = run_evaluation()

    print("\n" + "=" * 60)
    print("EVALUATION COMPLETED")
    print("Total examples evaluated:", len(evaluation_results))
