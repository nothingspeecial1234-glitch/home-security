
# PROJECT: LOGIC-BASED HOME SECURITY SYSTEM
# Concepts: Propositional Logic and Forward Chaining

# STEP 1: KNOWLEDGE BASE (LOGICAL RULES)

rules = [
    ({"motion", "night"}, set(), "suspicious"),
    ({"door_open"}, {"owner_home"}, "suspicious"),
    ({"window_open"}, {"owner_home"}, "suspicious"),
    ({"suspicious"}, {"owner_home"}, "intrusion"),
    ({"intrusion"}, set(), "alarm"),
    ({"smoke"}, set(), "fire"),
    ({"fire"}, set(), "emergency"),
    ({"emergency"}, set(), "alarm"),
    ({"alarm"}, set(), "notification"),
    ({"motion", "owner_home"}, {"night"}, "normal_activity")
]


# STEP 2: FORWARD CHAINING ALGORITHM

def forward_chaining(initial_facts):

    facts = set(initial_facts)

    print("\nInitial Facts:")
    print(sorted(facts))

    print("\nInference Sequence:")

    changed = True

    while changed:
        changed = False

        for positive, negative, conclusion in rules:

            if positive.issubset(facts) and negative.isdisjoint(facts):

                if conclusion not in facts:
                    facts.add(conclusion)

                    print("Inferred:", conclusion)

                    changed = True

    return facts


# STEP 3: DISPLAY FINAL RESULT

def display_result(facts):

    print("\n----- FINAL SECURITY REPORT -----")

    if "alarm" in facts:
        print("ALARM TRIGGERED!")

    else:
        print("No Alarm. Home is Safe.")

    if "fire" in facts:
        print("WARNING: FIRE DETECTED!")

    if "intrusion" in facts:
        print("WARNING: INTRUSION DETECTED!")

    if "notification" in facts:
        print("Notification Sent!")

    if "normal_activity" in facts:
        print("Normal Activity Detected.")

    print("\nAll Derived Facts:")
    print(sorted(facts))

    print("---------------------------------")


# STEP 4: TEST SCENARIOS

scenarios = {

    "SCENARIO 1: ALL CLEAR": {
        "owner_home"
    },

    "SCENARIO 2: INTRUSION ATTEMPT": {
        "door_open", "night"
    },

    "SCENARIO 3: FIRE DETECTION": {
        "smoke"
    },

    "SCENARIO 4: FALSE POSITIVE": {
        "motion", "night", "owner_home"
    }
}


# STEP 5: RUN ALL SCENARIOS

for scenario_name, sensor_facts in scenarios.items():

    print("\n\n====================================")
    print(scenario_name)
    print("====================================")

    final_facts = forward_chaining(sensor_facts)

    display_result(final_facts)


print("\nALL TEST SCENARIOS COMPLETED!")
