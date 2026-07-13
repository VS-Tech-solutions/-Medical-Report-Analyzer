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
    print("\nCleaned Preview:")
    print(report["cleaned_text"][:600])


if __name__ == "__main__":
    main()
