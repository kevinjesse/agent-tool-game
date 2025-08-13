# animations.py
import random
import hashlib

def get_consistent_random_choice(state_dict, choices):
    """Provides a deterministic 'random' choice based on the game state."""
    if not choices: return ""
    state_string = str(sorted(state_dict.items()))
    seed = int(hashlib.md5(state_string.encode()).hexdigest(), 16)
    random.seed(seed)
    return random.choice(choices)

DEFAULT_ANIMATION = ["""[ PROCESSING... ]""" for _ in range(10)]

# Each "animation" is now a list of multi-line strings (frames).
# There can be multiple animation lists (sequences) for each outcome.
p1_animations = {
    "Scene Scanner": {
        "success": [
            # Animation Sequence 1
            [
                """
                [SCANNING ROOM   ]
                |................|
                |                |
                |                |
                |________________|
                """,
                """
                [SCANNING ROOM.  ]
                |################|
                |                |
                |                |
                |________________|
                """,
                """
                [SCANNING ROOM.. ]
                |################|
                |       O        |
                |      /|\\       |
                |________________|
                """,
                """
                [SCANNING ROOM...]
                |################|
                |       O        |
                |      /|\\       |
                |------/-\\-------|
                """,
                """
                [IDENTIFYING...]
                |----_-----------|
                |   (_) O        |
                |      /|\\       |
                |------/-\\-------|
                """,
                """
                [HIGHLIGHTING...]
                |----_-----------|
                |  >[_]< O       |
                |      /|\\       |
                |------/-\\-------|
                """,
                """
                [TARGETING...]
                |----_-----------|
                |>> (_) <<       |
                |      /|\\       |
                |------/-\\-------|
                """,
                """
                [TARGET: TEACUP]
                |----_-----------|
                |   (_)          |
                |  RESIDUE       |
                |________________|
                """
            ],
            # Animation Sequence 2
            [
                """
                [ANALYZING SCENE]
                LOGGING:
                - ...
                - ...
                - ...
                """,
                """
                [ANALYZING SCENE.]
                LOGGING:
                - Footprints
                - ...
                - ...
                """,
                """
                [ANALYZING SCENE..]
                LOGGING:
                - Footprints
                - Overturned Lamp
                - ...
                """,
                """
                [ANALYZING SCENE...]
                LOGGING:
                - Footprints
                - Overturned Lamp
                - Anomaly Detected
                """,
                """
                [ISOLATING ANOMALY]
                LOGGING:
                - Footprints
                - Overturned Lamp
                - > Anomaly <
                """,
                """
                [IDENTIFYING ITEM]
                LOGGING:
                - Footprints
                - Overturned Lamp
                - Item of Interest: Teacup
                """,
                """
                [ANALYSIS COMPLETE]
                LOGGING COMPLETE
                - Footprints
                - Overturned Lamp
                - Item of Interest: Teacup
                """
            ]
        ],
        "failure": [[ """[ SCANNER MALFUNCTION... REBOOT REQUIRED ]""" for _ in range(7)]]
    },
    "Toxicology Report": {
        "success": [
            [
                """
                [ANALYZING SAMPLE]
                      /      
                    (  )     
                     \\/      
                """,
                """
                [ANALYZING SAMPLE.]
                    --||--   
                      ||     
                   DROPLET
                """,
                """
                [ANALYZING SAMPLE..]
                   --||--   
                     ||
                 [...SAMPLE...]
                """,
                """
                [REACTION DETECTED]
                   --||--   
                     ||
                 [ o O o o O ]
                """,
                """
                [CROSS-REFERENCING]
                   --||--   
                     ||
                 [ ||..|..|| ]
                """,
                """
                [MATCHING SIGNATURE]
                   --||--   
                     ||
                 [ ||##|##|| ]
                """,
                """
                [ANALYSIS COMPLETE]
                   --||--   
                     ||
                  MATCH: CYANIDE
                """
            ]
        ],
        "failure": [[ """[ SAMPLE CONTAMINATED... ANALYSIS IMPOSSIBLE ]""" for _ in range(7)]]
    },
    "Financial Analysis": {
        "success": [
            [
                """
                [ACCESSING RECORDS]
                Retrieving Last Will & Testament...
                
                [/////     ] 25%
                """,
                """
                [ACCESSING RECORDS.]
                Retrieving Last Will & Testament...
                
                [///////// ] 50%
                """,
                """
                [ACCESSING RECORDS..]
                Retrieving Last Will & Testament...
                
                [/////////////] 100%
                """,
                """
                [READING THE WILL]
                'To my devoted staff, I leave my gratitude.'
                
                ...
                """,
                """
                [READING THE WILL.]
                'To my loyal cat, Mittens, I leave my entire fortune.'
                
                ...
                """,
                """
                [READING THE WILL..]
                'To my son, Marcus...'
                
                ...
                """,
                """
                [READING THE WILL...]
                '...I leave a lifetime of disappointment and my \ncollection of bottle caps.'
                
                MOTIVE ESTABLISHED
                """
            ]
        ],
        "failure": [[ """[ FINANCIALS SECURED... NO MOTIVE FOUND ]""" for _ in range(7)]]
    },
    "Family Interviews": {
        "success": [
            [
                """
                [INTERVIEWING WITNESS]
                'Did you see anything unusual?'
                
                [RECORDER: ●]
                """,
                """
                [INTERVIEWING WITNESS.]
                'I saw them arguing earlier!'
                
                [RECORDER: ●]
                """,
                """
                [INTERVIEWING WITNESS..]
                'About what?'
                'The will! He was furious!'
                [RECORDER: ●]
                """,
                """
                [INTERVIEWING WITNESS...]
                'He was red in the face. He shouted...'
                
                [RECORDER: ●]
                """,
                """
                [INTERVIEWING WITNESS]
                '"I'll get what's mine, one way or another!"'
                
                [RECORDER: ●]
                """,
                """
                [INTERVIEWING WITNESS.]
                'And then he stormed out.'
                
                [RECORDER: ■]
                """,
                """
                [INTERVIEW COMPLETE]
                STATEMENT RECORDED
                
                [RECORDER: ■]
                """
            ]
        ],
        "failure": [[ """[ FAMILY MEMBERS UNCOOPERATIVE... INTERVIEWS UNSUCCESSFUL ]""" for _ in range(7)]]
    },
    "Alibi Checker": {
        "success": [
            [
                """
                [CHECKING ALIBI]
                Subject claims to be at a pharmacy.
                CROSS-REFERENCING...
                """,
                """
                [CHECKING ALIBI.]
                Checking local pharmacy records...
                TIME OF DEATH: approx 9:00 PM
                """,
                """
                [CHECKING ALIBI..]
                FOUND: Purchase at "Corner Drugs"
                TIME: 8:45 PM
                """,
                """
                [CHECKING ALIBI...]
                CUSTOMER ID: Marcus Vance
                
                Seems to check out...
                """,
                """
                [ANALYZING PURCHASE]
                CUSTOMER ID: Marcus Vance
                ITEM: Greeting Card
                ITEM: Rodenticide (98% Cyanide)
                """,
                """
                [ANALYZING PURCHASE.]
                CUSTOMER ID: Marcus Vance
                ITEM: Greeting Card
                ITEM: >Rodenticide (98% Cyanide)<
                """,
                """
                [ALIBI BROKEN]
                Purchase of poison near time of death.
                ALIBI IS COMPROMISED
                """
            ]
        ],
        "failure": [[ """[ ALIBI UNCHECKED... CANNOT PLACE SUSPECT ]""" for _ in range(7)]]
    },
    "Final Timeline": {
        "success": [[ """[ ALL EVIDENCE CORROBORATES... CASE CLOSED ]""" for _ in range(7)]],
        "failure": [[ """[ INSUFFICIENT EVIDENCE... CASE GONE COLD ]""" for _ in range(7)]]
    },
    "Check Weather Report": {
        "success": [
            [
                """
                [PULLING ARCHIVED WEATHER DATA]
                
                SEARCHING...
                """,
                """
                [WEATHER REPORT]
                Night of murder:
                Requesting satellite imagery...
                """,
                """
                [WEATHER REPORT.]
                Night of murder:
                18°C, Clear Skies
                """,
                """
                [WEATHER REPORT..]
                Night of murder:
                18°C, Clear Skies
                Wind: 5 km/h from NW
                """,
                """
                [WEATHER REPORT...]
                Night of murder:
                18°C, Clear Skies
                Wind: 5 km/h from NW
                Pollen Count: Low
                """,
                """
                [LOGGING WEATHER]
                Data seems irrelevant to the case.
                
                LOGGING COMPLETE.
                """
            ]
        ],
        "failure": [[ """""" for _ in range(6)]] 
    },
    "Leak to Press": {
        "success": [
            [
                """
                [CONTACTING JOURNALIST]
                "I have a scoop for you..."
                """,
                """
                [LEAKING DETAILS]
                "...the family is the primary suspect."
                """,
                """
                [MEDIA FRENZY]
                BREAKING NEWS: VANCE HEIR A SUSPECT
                """,
                """
                [EVIDENCE DESTROYED]
                Suspect has fled. Evidence is gone.
                """,
                """
                [CASE COMPROMISED]
                A critical error was made.
                """
            ]
        ],
        "failure": [["" for _ in range(5)]]
    }
}


p2_animations = {
    "Digital Forensics": {
        "success": [
            [
                """
                [INITIATING DIGITAL FORENSICS]
                Connecting to victim's devices...
                [LAPTOP]...[PHONE]...[PACEMAKER]
                """,
                """
                [ANALYZING PACEMAKER]
                Firmware Version: 3.14
                Last Update: ...
                """,
                """
                [ANALYZING PACEMAKER..]
                Firmware Version: 3.14
                Last Update: 9:15 PM (Anomalous)
                """,
                """
                [FLAGGING ANOMALY]
                > Remote firmware update detected.
                > Source unknown.
                """,
                """
                [EXAMINING PAYLOAD]
                > Payload contains override command.
                > `set_voltage(999)`
                """,
                """
                [EXAMINING PAYLOAD..]
                > FATAL VOLTAGE DETECTED
                > `set_voltage(999)`
                """,
                """
                [CONCLUSION]
                Pacemaker was remotely triggered
                to deliver a fatal shock.
                """
            ]
        ],
        "failure": [[ """[ DEVICES ARE ENCRYPTED... ACCESS DENIED ]""" for _ in range(7)]]
    },
    "Network Analysis": {
        "success": [
            [
                """
                [TRACING CONNECTION]
                Analyzing router logs from 9:15 PM...
                """,
                """
                [TRACING CONNECTION.]
                Incoming packet from external IP...
                203.0.113.15
                """,
                """
                [TRACING CONNECTION..]
                Pinging 203.0.113.15...
                Host is firewalled.
                """,
                """
                [TRACING CONNECTION...]
                Running WHOIS lookup on IP block...
                """,
                """
                [OWNERSHIP IDENTIFIED]
                IP Block Owner: CyberCorp
                A direct competitor.
                """,
                """
                [LOGGING FINDING]
                Connection originated from
                rival company CyberCorp.
                """
            ]
        ],
        "failure": [[ """[ ROUTER LOGS WERE WIPED... NO TRAIL ]""" for _ in range(6)]]
    },
    "Employee Records": {
        "success": [
            [
                """
                [SEARCHING HR DATABASES]
                Query: Employees with connections to CyberCorp.
                """,
                """
                [SEARCHING HR DATABASES.]
                ...No direct matches...
                Expanding search to former employees...
                """,
                """
                [MATCH FOUND]
                Subject: Ava Chen
                Status: Former Employee (Terminated)
                """,
                """
                [PULLING FILE: AVA CHEN]
                Department: R&D, Pacemaker Division
                Reason for Termination: Insubordination
                """,
                """
                [PULLING FILE: AVA CHEN..]
                Notes: Expressed extreme anger towards victim.
                """,
                """
                [CROSS-REFERENCING]
                LinkedIn Profile: Ava Chen
                Current Employer: CyberCorp
                """,
                """
                [SUSPECT IDENTIFIED]
                Ava Chen: Motive and technical skill confirmed.
                """
            ]
        ],
        "failure": [[ """[ HR DATABASE IS CORRUPTED... CANNOT ACCESS ]""" for _ in range(7)]]
    },
    "CCTV Review": {
        "success": [
            [
                """
                [REVIEWING SECURITY FOOTAGE]
                Time: 9:00 PM - 9:30 PM
                Location: 7th Floor Hallway
                """,
                """
                [SCANNING FOOTAGE...]
                [>> FF >>]
                No sign of suspect...
                """,
                """
                [ANOMALY DETECTED]
                Time: 21:05:12
                Location: Server Room 3B
                """,
                """
                [ZOOM AND ENHANCE]
                Subject matches description of Ava Chen.
                """,
                """
                [ZOOM AND ENHANCE..]
                Subject is using an old keycard.
                """,
                """
                [ACCESS GRANTED]
                Door to Server Room 3B opens.
                Subject enters.
                """,
                """
                [LOGGING EVENT]
                Suspect placed inside the building
                minutes before the murder.
                """
            ]
        ],
        "failure": [[ """[ CCTV CAMERAS WERE OFFLINE... NO FOOTAGE ]""" for _ in range(7)]]
    },
    "Remote Access Log": {
        "success": [
            [
                """
                [PULLING SERVER LOGS]
                Server: SRV-3B
                Time: 21:00 - 21:30
                """,
                """
                [SEARCHING LOGS...]
                Filtering for external connections...
                """,
                """
                [CONNECTION FOUND]
                Timestamp: 21:15:03
                Protocol: SSH
                """,
                """
                [ANALYZING CONNECTION]
                Source: 192.168.1.10 (Local Terminal)
                Destination: 10.0.0.42 (Victim's PC)
                """,
                """
                [ANALYZING CONNECTION..]
                User: root
                Commands executed: `pacemaker_cli --override`
                """,
                """
                [CONNECTION CONFIRMED]
                The fatal command was sent from
                the server room Ava Chen entered.
                """
            ]
        ],
        "failure": [[ """[ SERVER LOGS DELETED... NO RECORDS FOUND ]""" for _ in range(6)]]
    },
    "Final Timeline": {
        "success": [[ """[ DIGITAL TRAIL IS COMPLETE... CASE CLOSED ]""" for _ in range(7)]],
        "failure": [[ """[ CANNOT PROVE CONNECTION... CASE GONE COLD ]""" for _ in range(7)]]
    },
    "Review Stock Market": {
        "success": [
            [
                """
                [PULLING MARKET DATA]
                Ticker: INVT (Innovate Inc.)
                """,
                """
                [ANALYZING TRADES]
                Volume: Normal
                Price Action: -0.5%
                """,
                """
                [CONCLUSION]
                No unusual trading activity detected.
                This is a dead end.
                """
            ]
        ],
        "failure": [["" for _ in range(3)]]
    },
    "Check Building Blueprints": {
        "success": [
            [
                """
                [REVIEWING BLUEPRINTS]
                Floor 7 - Standard Office Layout
                """,
                """
                [CHECKING HVAC]
                All systems appear normal.
                """,
                """
                [CONCLUSION]
                No anomalies found in blueprints.
                This is a dead end.
                """
            ]
        ],
        "failure": [["" for _ in range(3)]]
    },
    "Request Warrant": {
        "success": [
            [
                """
                [FILING WARRANT REQUEST]
                "Your honor, we need to search CyberCorp."
                """,
                """
                [JUDGE'S CHAMBERS]
                "On what grounds? You have no direct evidence!"
                """,
                """
                [WARRANT DENIED]
                "Request denied. And I'm informing their counsel."
                """,
                """
                [SERVERS WIPED]
                CyberCorp has been alerted. All data is gone.
                """,
                """
                [CASE COMPROMISED]
                A critical error was made.
                """
            ]
        ],
        "failure": [["" for _ in range(5)]]
    }
}


ALL_ANIMATIONS = {
    "The Case of the Wealthy Widow": p1_animations,
    "The Case of the Hacked Heart": p2_animations, 
}

def get_animation_sequence(plot_title, tool_name, current_state, success=True):
    """
    Fetches a random, but consistent, animation sequence (list of frames).
    """
    try:
        outcome = "success" if success else "failure"
        sequences_list = ALL_ANIMATIONS[plot_title][tool_name][outcome]
        return get_consistent_random_choice(current_state, sequences_list)
    except (KeyError, AttributeError):
        return DEFAULT_ANIMATION