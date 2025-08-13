# plots.py

class Tool:
    def __init__(self, name, emoji, description, check_preconditions, success_effect, success_messages, failure_messages, easy_failure_messages=None, is_red_herring=False, is_trap=False):
        self.name = name
        self.emoji = emoji
        self.description = description
        self.check_preconditions = check_preconditions
        self.success_effect = success_effect
        self.success_messages = success_messages
        self.failure_messages = failure_messages
        self.easy_failure_messages = easy_failure_messages or failure_messages
        self.is_red_herring = is_red_herring
        self.is_trap = is_trap # A new flag for dangerous tools

# PLOT 1: The Disinherited Son
plot1 = {
    "title": "The Case of the Wealthy Widow",
    "victim": "Eleonora Vance",
    "scenario": "Wealthy philanthropist Eleonora Vance is found dead in her study. The cause of death is poison. Her family, known for its internal disputes over inheritance, are all potential suspects.",
    "tools": {
        "Scene Scanner": Tool(
            name="Scene Scanner", emoji="📸", description="Scan the room for physical evidence.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({"evidence": "A half-empty teacup with a strange residue."}),
            success_messages=["**SUCCESS:** You find a teacup with an unusual, almond-smelling residue."],
            failure_messages=[]
        ),
        "Toxicology Report": Tool(
            name="Toxicology Report", emoji="🧪", description="Analyze substances found at the scene.",
            check_preconditions=lambda state: "evidence" in state,
            success_effect=lambda state: state.update({"poison_id": "Cyanide"}),
            success_messages=["**SUCCESS:** The lab confirms the residue is a fast-acting cyanide poison."],
            failure_messages=["**ERROR:** No substances have been collected to analyze."],
            easy_failure_messages=["**HINT:** You need to find some physical evidence first. Try using the Scene Scanner."]
        ),
        "Financial Analysis": Tool(
            name="Financial Analysis", emoji="💰", description="Review the victim's recent financial records and will.",
            check_preconditions=lambda state: "poison_id" in state,
            success_effect=lambda state: state.update({"motive": "The victim's son, Marcus Vance, was recently disinherited."}),
            success_messages=["**SUCCESS:** You uncover the victim's will. Her son, Marcus, was cut out completely just last week."],
            failure_messages=["**ERROR:** Financial records seem normal without a clear motive to look for."],
            easy_failure_messages=["**HINT:** A poison was involved. You should probably identify it with a Toxicology Report to understand the case better."]
        ),
        "Family Interviews": Tool(
            name="Family Interviews", emoji="🗣️", description="Question the immediate family members.",
            check_preconditions=lambda state: "motive" in state,
            success_effect=lambda state: state.update({"suspect_statement": "Marcus Vance was seen arguing with his mother on the day of her death."}),
            success_messages=["**SUCCESS:** A family member confirms Marcus had a volatile argument with his mother about the will."],
            failure_messages=["**DEAD END:** Without a lead, the family members just blame each other."],
            easy_failure_messages=["**HINT:** You need a motive to effectively question the family. A Financial Analysis might reveal who had the most to gain."]
        ),
        "Alibi Checker": Tool(
            name="Alibi Checker", emoji="🕒", description="Verify the alibis of key suspects.",
            check_preconditions=lambda state: "suspect_statement" in state,
            success_effect=lambda state: state.update({"alibi_broken": True}),
            success_messages=["**SUCCESS:** Marcus claims he was at a bar, but his credit card was used at a pharmacy known to sell cyanide-based rodenticide."],
            failure_messages=["**ERROR:** You don't have a specific suspect or timeframe to check."],
            easy_failure_messages=["**HINT:** You can't check an alibi without a statement. Conduct Family Interviews first."]
        ),
        "Final Timeline": Tool(
            name="Final Timeline", emoji="📊", description="Construct the final sequence of events.",
            check_preconditions=lambda state: state.get("alibi_broken", False),
            success_effect=lambda state: state.update({"case_closed": True}),
            success_messages=["**CASE CLOSED:** Marcus Vance had motive (disinherited), means (cyanide purchase), and opportunity. You have your killer."],
            failure_messages=["**INCOMPLETE DATA:** The timeline has too many gaps to be conclusive."],
            easy_failure_messages=["**HINT:** You need to break a suspect's story before you can close the case. Use the Alibi Checker."]
        ),
        "Check Weather Report": Tool(
            name="Check Weather Report", emoji="🌦️", description="Check the weather from the night of the murder.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({}), # Does nothing
            success_messages=["**SUCCESS:** The weather was clear and calm on the night of the murder. This doesn't seem relevant."],
            failure_messages=[],
            is_red_herring=True
        ),
        "Analyze Handwriting": Tool(
            name="Analyze Handwriting", emoji="✍️", description="Analyze the victim's handwriting in a diary.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({}),
            success_messages=["**SUCCESS:** The victim's handwriting shows signs of stress, but nothing out of the ordinary for a person of her age and status."],
            failure_messages=[],
            is_red_herring=True
        ),
        "Leak to Press": Tool(
            name="Leak to Press", emoji="📰", description="Anonymously leak details of the case to a journalist.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({"case_failed": True}),
            success_messages=["**CRITICAL MISTAKE:** The story causes a media frenzy! The suspect is alerted and destroys key evidence. The case is unwinnable."],
            failure_messages=[],
            is_trap=True
        )
    }
}

plot2 = {
    "title": "The Case of the Hacked Heart",
    "victim": "Julian Croft, CEO of Innovate Inc.",
    "scenario": "Tech CEO Julian Croft dies suddenly at his desk. There are no signs of forced entry or physical struggle. The cause of death is listed as heart failure, but his advanced pacemaker has a history of being 'hackable'.",
    "tools": {
        "Digital Forensics": Tool(
            name="Digital Forensics", emoji="💻", description="Analyze the victim's personal and work computers.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({"pacemaker_log": "Pacemaker firmware was accessed remotely at 9:15 PM."}),
            success_messages=["**SUCCESS:** The victim's pacemaker logs show a remote firmware update was pushed at 9:15 PM, causing a fatal malfunction."],
            failure_messages=[]
        ),
        "Network Analysis": Tool(
            name="Network Analysis", emoji="📡", description="Trace the origin of the remote access signal.",
            check_preconditions=lambda state: "pacemaker_log" in state,
            success_effect=lambda state: state.update({"source_ip": "Originated from a rival company's IP block."}),
            success_messages=["**SUCCESS:** The remote signal originated from an IP address block belonging to a direct competitor, CyberCorp."],
            failure_messages=["**ERROR:** No malicious network traffic to trace."],
            easy_failure_messages=["**HINT:** You need a digital trail to follow. Start with Digital Forensics."]
        ),
        "Employee Records": Tool(
            name="Employee Records", emoji="👤", description="Check for connections between Innovate Inc. and CyberCorp.",
            check_preconditions=lambda state: "source_ip" in state,
            success_effect=lambda state: state.update({"suspect": "Ava Chen, a former Innovate Inc. engineer."}),
            success_messages=["**SUCCESS:** You find a lead: Ava Chen, a top engineer, was fired by the victim last month and immediately hired by CyberCorp."],
            failure_messages=["**DEAD END:** No obvious connections without knowing which company to look into."],
            easy_failure_messages=["**HINT:** You need to know where the attack came from. Use Network Analysis to find a source."]
        ),
        "CCTV Review": Tool(
            name="CCTV Review", emoji="📹", description="Review security footage from the office.",
            check_preconditions=lambda state: "suspect" in state,
            success_effect=lambda state: state.update({"suspect_location": "Ava Chen was seen near the building."}),
            success_messages=["**SUCCESS:** CCTV shows Ava Chen using her old keycard to access a server closet in the building shortly before the murder."],
            failure_messages=["**ERROR:** Hours of footage show nothing unusual without knowing who to look for."],
            easy_failure_messages=["**HINT:** You need a suspect to look for in the footage. Check Employee Records."]
        ),
        "Remote Access Log": Tool(
            name="Remote Access Log", emoji="📜", description="Check the server closet's remote access logs.",
            check_preconditions=lambda state: "suspect_location" in state,
            success_effect=lambda state: state.update({"access_confirmed": True}),
            success_messages=["**SUCCESS:** The server logs confirm a connection was made from that closet to the victim's pacemaker at 9:15 PM."],
            failure_messages=["**ERROR:** No specific server or time to investigate."],
            easy_failure_messages=["**HINT:** You need to know where and when to look. Review the CCTV footage first."]
        ),
        "Final Timeline": Tool(
            name="Final Timeline", emoji="📊", description="Construct the final sequence of events.",
            check_preconditions=lambda state: state.get("access_confirmed", False),
            success_effect=lambda state: state.update({"case_closed": True}),
            success_messages=["**CASE CLOSED:** Ava Chen had motive (revenge), means (technical skill), and opportunity (physical access). She's the killer."],
            failure_messages=["**INCOMPLETE DATA:** The digital trail is incomplete."],
            easy_failure_messages=["**HINT:** Confirm the final piece of the puzzle. Check the Remote Access Log."]
        ),
        "Review Stock Market": Tool(
            name="Review Stock Market", emoji="📈", description="Check for unusual stock market activity.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({}),
            success_messages=["**SUCCESS:** Innovate Inc.'s stock dipped slightly after the CEO's death, which is expected. Nothing suspicious here."],
            failure_messages=[],
            is_red_herring=True
        ),
        "Check Building Blueprints": Tool(
            name="Check Building Blueprints", emoji="🗺️", description="Review the architectural blueprints of the office building.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({}),
            success_messages=["**SUCCESS:** The blueprints show standard electrical and HVAC systems. Nothing seems out of place or relevant to the case."],
            failure_messages=[],
            is_red_herring=True
        ),
        "Request Warrant": Tool(
            name="Request Warrant", emoji="⚖️", description="Request a warrant to search CyberCorp headquarters.",
            check_preconditions=lambda state: True,
            success_effect=lambda state: state.update({"case_failed": True}),
            success_messages=["**CRITICAL MISTAKE:** You requested a warrant too early! The judge denies it for lack of evidence, and now CyberCorp is aware of your investigation. They've wiped their servers clean."],
            failure_messages=[],
            is_trap=True
        )
    }
}

ALL_PLOTS = {
    "The Case of the Wealthy Widow": plot1,
    "The Case of the Hacked Heart": plot2,
}

def get_plot(title):
    """Returns the full plot dictionary for a given title."""
    return ALL_PLOTS.get(title)
