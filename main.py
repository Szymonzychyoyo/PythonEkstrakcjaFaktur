from pathlib import Path

from src.ocr.extractor import extract_text
from src.text_processing.normalization import normalize_text, split_into_lines
from src.detection.line_detection import find_relevant_lines
from src.selection.selector import select_single_value
from src.parsing.amount_parser import parse_amount
from src.parsing.date_parser import parse_issue_date
from src.db.invoice_repository import save_invoice
from src.llm.ollama_client import OllamaClient


INPUT_DIR = Path("data/input")


def ask_user_acceptance(llm_result: dict) -> bool:
    """
    Pyta użytkownika w konsoli czy akceptuje dane z LLM
    """
    print("\n🤖 LLM zaproponował następujące dane:")
    print(f"  amount_due : {llm_result.get('amount_due')}")
    print(f"  issue_date: {llm_result.get('issue_date')}")

    while True:
        decision = input("\nCzy akceptujesz te dane? [y/n]: ").strip().lower()
        if decision == "y":
            return True
        if decision == "n":
            return False
        print("❗ Wpisz tylko 'y' lub 'n'")


def main():
    llm = OllamaClient(model="llama3")

    for file in INPUT_DIR.iterdir():
        print(f"\n {file.name}")
        raw_text = extract_text(file)

        normalized_text = normalize_text(raw_text)
        lines = split_into_lines(normalized_text)

        detected = find_relevant_lines(lines)

        amount_line = select_single_value(
            detected["amount_due"],
            priority_keywords=["do zapłaty", "razem do zapłaty"]
        )

        issue_date_line = select_single_value(
            detected["issue_date"],
            priority_keywords=["data wystawienia"]
        )

        print(f"  • linia kwoty: {amount_line or '-'}")
        print(f"  • linia daty:  {issue_date_line or '-'}")

        amount = parse_amount(amount_line)
        issue_date = parse_issue_date(issue_date_line)

        if amount is not None and issue_date is not None:
            status = "OK"
        else:
            status = "NEED_REVIEW"
        if status == "OK" and amount is not None and amount < 10:
            status = "NEED_REVIEW"

        if status == "NEED_REVIEW":
            llm_result = llm.extract_invoice_data(raw_text)

            print("  🤖 LLM fallback:", llm_result)

            if llm_result.get("amount_due") or llm_result.get("issue_date"):
                accepted = ask_user_acceptance(llm_result)

                if accepted:
                    amount = llm_result.get("amount_due")
                    issue_date = llm_result.get("issue_date")
                    status = "OK_LLM"
                    print("✅ Dane zaakceptowane (OK_LLM)")
                else:
                    print("❌ Dane odrzucone (pozostaje NEED_REVIEW)")

        save_invoice(
            filename=file.name,
            amount=amount,
            issue_date=issue_date,
            status=status,
            raw_text=raw_text
        )

        print(f"  ✅ status: {status}, kwota: {amount}, data: {issue_date}")


if __name__ == "__main__":
    main()
