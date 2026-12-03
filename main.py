    if update_choice in ("yes", "y"):
        new_person = input("Enter New Holder's Name / Handover Desk: ").strip()
        new_phone = get_valid_phone()
        new_location = input("Enter Current Location where the item is kept: ").strip()

        if found_record is not None:
            found_record.finder_name = new_person
            found_record.phone = new_phone
            found_record.location = new_location
            print(f"Found ID {found_record.item_id} updated with {new_person}'s details ({new_phone}) at {new_location}.")
        else:
            # If no Found record existed yet, create one so people searching can find it
            new_found_id = NEXT_ID
            NEXT_ID += 1
            all_items.append(
                FoundItem(
                    new_found_id,
                    target_item.name,
                    target_item.category,
                    target_item.color,
                    target_item.desc,
                    new_location,
                    target_item.date,
                    new_person,
                    new_phone,
                )
            )
            print(f"New Found record (ID {new_found_id}) created with {new_person}'s details ({new_phone}) at {new_location}.")

    save_all_items(all_items)


# --- Core Feature 6: Summary Statistics Table ---
def view_statistics():
    print("\n--- Summary & Statistics ---")
    all_items = load_all_items()

    total_lost = 0
    total_found = 0
    claimed_lost = 0

    for item in all_items:
        if item.item_type == "LOST":
            total_lost += 1
            if item.get_status().lower() == "claimed":
                claimed_lost += 1
        elif item.item_type == "FOUND":
            total_found += 1

    rate = (claimed_lost / total_lost * 100) if total_lost > 0 else 0

    print("+------------------------+--------+")
    print("| Metric                 | Count  |")
    print("+------------------------+--------+")
    print(f"| Total Records in DB    | {len(all_items):<6} |")
    print(f"| Total Lost Reports     | {total_lost:<6} |")
    print(f"| Total Found Reports    | {total_found:<6} |")
    print(f"| Claimed Lost Items     | {claimed_lost:<6} |")
    print(f"| Claim Rate             | {rate:>5.1f}% |")
    print("+------------------------+--------+")

    print("\nCategory Breakdown:")
    print(f"{'Category':<14} {'Lost':<8} {'Found':<8}")
    print("-" * 30)
    for cat in CATEGORIES:
        l_count = 0
        f_count = 0
        for item in all_items:
            if item.category.lower() == cat.lower():
                if item.item_type == "LOST":
                    l_count += 1
                else:
                    f_count += 1
        print(f"{cat:<14} {l_count:<8} {f_count:<8}")


# --- Main Menu Loop ---
def main():
    setup_sample_data()
    while True:
        print("\n=== FindBack: Smart Lost & Found System ===")
        print("1. Report a Lost Item     - Register an item YOU lost (gets a unified ID)")
        print("2. Report a Found Item    - Log an unclaimed item YOU found on campus")
        print("3. Search All Records     - Search by keyword or view the entire database")
        print("4. Find & Claim Lost Item - Enter a Lost ID for matches or a Found ID to claim")
        print("5. Undo Claim (Re-open)   - Re-open a Claimed item and update holder details")
        print("6. View Statistics        - View total reports, category counts, and claim rate")
        print("7. Exit                   - Close the program")

        choice = input("\nChoose an option (1-7): ").strip()

        if choice == "1":
            report_item("LOST")
        elif choice == "2":
            report_item("FOUND")
        elif choice == "3":
            search_items()
        elif choice == "4":
            find_and_claim_item()
        elif choice == "5":
            undo_claim()
        elif choice == "6":
            view_statistics()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Please enter a valid number from 1 to 7.")


if __name__ == "__main__":
    main()
