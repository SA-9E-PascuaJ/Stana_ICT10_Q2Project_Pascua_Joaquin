from pyscript import document

# Seatwork 1
def result_checker(event=None):
    club_members = ["Mr. BANG", "Mrs. POP", "Uncle Pop Drop"]

    f_name = document.getElementById("first_name").value.strip()
    l_name = document.getElementById("last_name").value.strip()

    output = document.getElementById("output")

    if not f_name or not l_name:
        output.innerHTML = "Please enter your first name and last name."
        return

    candidate_name = f"{f_name} {l_name}".title()

    member_list = [name.title() for name in club_members]

    if candidate_name in member_list:
        output.innerHTML = f"""
            <h5 style="color: #49358f;">Congratulations!</h5>
            <p>Congratulations {candidate_name}, you are a member of the club!</p>
        """
    else:
        output.innerHTML = f"""
            <h5>Verification Result</h5>
            <p>Sorry {candidate_name}, your name is not on the list of club members.</p>
        """

    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""


# Skills Test
elements = {
    "H": {"name": "Hydrogen", "number": 1, "mass": 1.008},
    "He": {"name": "Helium", "number": 2, "mass": 4.0026},
    "C": {"name": "Carbon", "number": 6, "mass": 12.011},
    "N": {"name": "Nitrogen", "number": 7, "mass": 14.007},
    "O": {"name": "Oxygen", "number": 8, "mass": 15.999},
    "F": {"name": "Fluorine", "number": 9, "mass": 18.998},
    "Ne": {"name": "Neon", "number": 10, "mass": 20.180},
    "P": {"name": "Phosphorus", "number": 15, "mass": 30.974},
    "S": {"name": "Sulfur", "number": 16, "mass": 32.06},
    "Cl": {"name": "Chlorine", "number": 17, "mass": 35.45},
    "Ar": {"name": "Argon", "number": 18, "mass": 39.948},
    "Se": {"name": "Selenium", "number": 34, "mass": 78.971},
    "Br": {"name": "Bromine", "number": 35, "mass": 79.904},
    "Kr": {"name": "Krypton", "number": 36, "mass": 83.798},
    "I": {"name": "Iodine", "number": 53, "mass": 126.90},
    "Xe": {"name": "Xenon", "number": 54, "mass": 131.29},
    "Rn": {"name": "Radon", "number": 86, "mass": 222}
}


def search(event=None):
    symbol = document.getElementById("symbol").value.strip().capitalize()
    result = document.getElementById("result")

    if symbol in elements:
        e = elements[symbol]

        result.innerHTML = f"""
            <h5 style="color: #49358f;">Element Information</h5>
            <p><strong>Element Symbol:</strong> {symbol}</p>
            <p><strong>Element Name:</strong> {e["name"]}</p>
            <p><strong>Atomic Number:</strong> {e["number"]}</p>
            <p><strong>Atomic Mass:</strong> {e["mass"]}</p>
        """
    else:
        result.innerHTML = f"""
            <p>The element '{symbol}' does not exist in the non-metals list.</p>
        """


# Drill 2
grade_7 = {"Ana Santos", "Ben Reyes", "Carla Lim"}
grade_8 = {"Dario Cruz", "Elena Tan", "Felix Go"}
grade_9 = {"Gina Diaz", "Hugo Ramos", "Isabel Co"}
grade_10 = {"Jared Uy", "Kara Bautista", "Leo Mendoza"}

master_set = grade_7 | grade_8 | grade_9 | grade_10


def add_member(event=None):
    global master_set

    first = document.getElementById("drill_first").value.strip()
    last = document.getElementById("drill_last").value.strip()

    output = document.getElementById("drill_output")

    if not first or not last:
        output.innerHTML = "Please enter both first name and last name."
        return

    full_name = f"{first} {last}".title()

    master_set.add(full_name)

    members_html = "".join(
        f'<span class="member-badge">{name}</span>'
        for name in sorted(master_set)
    )

    output.innerHTML = f"""
        <div style="color: #49358f; font-weight: 700; margin-bottom: 12px;">
            All Club Members
        </div>
        <div>{members_html}</div>
        <div class="total-box">
            <div class="total-number">{len(master_set)}</div>
            <div>Total Number of Members</div>
        </div>
    """

    document.getElementById("drill_first").value = ""
    document.getElementById("drill_last").value = ""
