import datetime
import csv
from pathlib import Path

DATA_FILE = Path("headache_records.csv")

class HeadacheEntry:
    def __init__(self, date, time, intensity, location, triggers, notes):
        self.date = date
        self.time = time
        self.intensity = intensity
        self.location = location
        self.triggers = triggers
        self.notes = notes

    def __repr__(self):
        return (
            f"Date: {self.date}  Time: {self.time}\n"
            f"Intensity: {self.intensity}/10\n"
            f"Location: {self.location}\n"
            f"Triggers: {self.triggers}\n"
            f"Notes: {self.notes}\n"
            f"{'-'*40}"
        )


class HeadacheTracker:
    LOCATIONS = [
        "Top middle", "Left temple", "Right temple", "Forehead",
        "Back of head", "Behind eyes", "Neck area", "Full head", 
    ]

    def __init__(self):
        self.records = []
        self.load_records()

    def current_date(self):
        return datetime.date.today().strftime("%Y-%m-%d")

    def current_time(self):
        return datetime.datetime.now().strftime("%H:%M")

    def add_record(self):
        print("\n--- Add Headache Record ---")
        self.display_intensity_scale()
        intensity = self.get_intensity()
        location = self.get_location()

        triggers = input("Possible triggers (comma-separated): ").strip()
        notes = input("Notes: ").strip()

        entry = HeadacheEntry(
            date=self.current_date(),
            time=self.current_time(),
            intensity=intensity,
            location=location,
            triggers=triggers,
            notes=notes,
        )

        self.records.append(entry)
        self.save_record(entry)
        print("✅ Headache entry recorded.\n")

    def display_intensity_scale(self):
        print("\nSelect intensity (1–10):")
        for i in range(1, 11):
            print(f"{i}. {'#' * i}")

    def get_intensity(self):
        while True:
            try:
                val = int(input("Enter intensity (1–10): "))
                if 1 <= val <= 10:
                    return val
            except ValueError:
                pass
            print("Invalid input. Try again.")

    def get_location(self):
        print("\nSelect location:")
        for i, loc in enumerate(self.LOCATIONS, 1):
            print(f"{i}. {loc}")

        while True:
            try:
                choice = int(input("Enter choice (1–8): "))
                if 1 <= choice <= len(self.LOCATIONS):
                    return self.LOCATIONS[choice - 1]
            except ValueError:
                pass
            print("Invalid input. Try again.")

    def show_records(self):
        if not self.records:
            print("\nNo headache records found.\n")
            return

        print("\n=== Headache Records ===")
        for r in self.records:
            print(r)

    def show_average_intensity(self):
        if not self.records:
            print("\nNo records available.\n")
            return

        avg = sum(r.intensity for r in self.records) / len(self.records)
        print(f"\nAverage Headache Intensity: {avg:.2f}/10\n")

    def save_record(self, entry):
        """Append new record to CSV."""
        new_file = not DATA_FILE.exists()
        with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["date", "time", "intensity", "location", "triggers", "notes"])
            writer.writerow([entry.date, entry.time, entry.intensity, entry.location, entry.triggers, entry.notes])

    def load_records(self):
        """Load existing records from CSV."""
        if not DATA_FILE.exists():
            return
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                entry = HeadacheEntry(
                    date=row["date"],
                    time=row["time"],
                    intensity=int(row["intensity"]),
                    location=row["location"],
                    triggers=row["triggers"],
                    notes=row["notes"],
                )
                self.records.append(entry)


def main():
    tracker = HeadacheTracker()

    while True:
        print("\n===== Headache Tracker =====")
        print("1. Add Record")
        print("2. View Records")
        print("3. Show Average Intensity")
        print("4. Exit")

        choice = input("Select an option: ").strip()
        if choice == "1":
            tracker.add_record()
        elif choice == "2":
            tracker.show_records()
        elif choice == "3":
            tracker.show_average_intensity()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
