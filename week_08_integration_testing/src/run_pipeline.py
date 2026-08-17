import argparse

from medical_report_analyzer.data_pipeline import load_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Week 2 data pipeline.")
    parser.add_argument("report_path", help="Path to a text medical report")
    args = parser.parse_args()

    report = load_report(args.report_path)

    print(f"File: {report['file_name']}")
    print(f"Characters: {report['character_count']}")
    print(f"Lines: {report['line_count']}")
    print("\nDetected Sections:")
    for name in report["preprocessed"]["sections"]:
        print(f"- {name}")

    print(f"\nSentences: {len(report['preprocessed']['sentences'])}")
    print(f"Tokens: {len(report['preprocessed']['tokens'])}")

    print("\nFirst 5 Sentences:")
    for sentence in report["preprocessed"]["sentences"][:5]:
        print(f"- {sentence}")

    print("\nExtracted Entities:")
    for entity in report["entities"]:
        print(f"- {entity['text']} [{entity['label']}] confidence={entity['confidence']}")

    print("\nAnalysis:")
    print(f"Classification: {report['analysis']['classification']}")
    print(f"Severity Score: {report['analysis']['severity_score']}")
    print("Key Findings:")
    for finding in report["analysis"]["key_findings"]:
        print(f"- {finding}")
    print("\nSummary:")
    print(report["analysis"]["summary"])


if __name__ == "__main__":
    main()
