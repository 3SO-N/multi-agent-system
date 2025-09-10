# Main entry point for the Multi-Agent System
import sys
import argparse
import os

# Fix terminal encoding on Windows to support UTF-8
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if sys.stderr.encoding and sys.stderr.encoding.lower() != "utf-8":
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Add the src directory to the Python path for correct imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    """Main function to run the system"""
    # Initialize argument parser
    parser = argparse.ArgumentParser(
        description="Multi-Agent System for research and report writing"
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Test all module imports without calling OpenAI"
    )
    parser.add_argument(
        "--query",
        type=str,
        help="Topic to research and write a report about"
    )

    args = parser.parse_args()

    # Test mode: import modules only without calling OpenAI
    if args.test:
        from orchestrator import OrchestratorAgent
        from tools import web_search, save_report
        from utils import setup_logging, ensure_dirs
        print("All modules loaded successfully")
        sys.exit(0)

    # Direct query mode via command line
    if args.query:
        query = args.query
    else:
        # Interactive mode: prompt user for query
        print("Welcome to the Multi-Agent Research and Report Writing System")
        print("-" * 50)
        query = input("Enter the topic to research: ").strip()

        if not query:
            print("Error: No topic was entered.")
            sys.exit(1)

    # Run the agent pipeline
    from orchestrator import OrchestratorAgent
    orchestrator = OrchestratorAgent()
    final_report = orchestrator.run(query)

    # Display report preview
    print("\nFinal Report Preview:")
    print("-" * 50)
    preview_lines = final_report.split("\n")[:10]
    print("\n".join(preview_lines))
    if len(final_report.split("\n")) > 10:
        print("...")
    print("-" * 50)
    print("Process completed successfully!")


if __name__ == "__main__":
    main()
