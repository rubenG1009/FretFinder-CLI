class Instrument:
    """Base class for string instruments."""
    def __init__(self, name, strings, tuning):
        self.name = name
        self.strings = strings  # List of notes for open strings
        self.num_strings = len(strings)
        self.notes_base = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

    def get_note(self, string_num, fret):
        if string_num < 1 or string_num > self.num_strings:
            return "Invalid String"
        
        # Get the base note of the string (e.g., 'E')
        # We use string_num - 1 because lists are 0-indexed
        starting_note = self.strings[string_num - 1]
        start_index = self.notes_base.index(starting_note)
        
        # Calculate the resulting note using modulo 12
        final_index = (start_index + fret) % 12
        return self.notes_base[final_index]

    def display_fretboard(self, string_num, fret):
        print(f"\n--- {self.name} Finder ---")
        print(f"Position: String {string_num}, Fret {fret}")
        print(f"Resulting Note: {self.get_note(string_num, fret)}")
        print("\nVisual Guide:")
        
        for i in range(1, self.num_strings + 1):
            string_label = f"String {i} ({self.strings[i-1]}): "
            if i == string_num:
                # Marking the fret position
                visual = "-" * (fret * 3) + "[X]" + "-" * 5
                print(f"{string_label}{visual}")
            else:
                visual = "-" * (fret * 3 + 3) + "---" + "-" * 5
                print(f"{string_label}{visual}")
        print("-" * 30)

# --- Subclasses for Abstraction ---

class AcousticGuitar(Instrument):
    def __init__(self):
        super().__init__("Acoustic Guitar", ["E", "A", "D", "G", "B", "E"], "Standard")

class ElectricGuitar(Instrument):
    def __init__(self):
        super().__init__("Electric Guitar", ["E", "A", "D", "G", "B", "E"], "Standard")

class ClassicalGuitar(Instrument):
    def __init__(self):
        super().__init__("Classical Guitar", ["E", "A", "D", "G", "B", "E"], "Standard")

class ElectricBass(Instrument):
    def __init__(self):
        super().__init__("Electric Bass", ["E", "A", "D", "G"], "Standard")

# --- Main CLI Logic ---

def main():
    print("🎸 WELCOME TO FRET-FINDER CLI 🎸")
    print("1. Acoustic Guitar")
    print("2. Electric Guitar")
    print("3. Classical Guitar")
    print("4. Electric Bass (4 Strings)")
    
    choice = input("\nSelect your instrument: ")
    
    catalog = {
        "1": AcousticGuitar(),
        "2": ElectricGuitar(),
        "3": ClassicalGuitar(),
        "4": ElectricBass()
    }
    
    instrument = catalog.get(choice)
    
    if instrument:
        try:
            s = int(input(f"Enter string number (1-{instrument.num_strings}): "))
            f = int(input("Enter fret number (0-22): "))
            instrument.display_fretboard(s, f)
        except ValueError:
            print("Error: Please enter valid numbers.")
    else:
        print("Invalid option. Please restart the program.")

if __name__ == "__main__":
    main()