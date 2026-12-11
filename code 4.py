from data import (
    places,
    place_details,
    place_distance,
    hostel_block
)

# Calculate Duration Ratings
durations = []

for place in places:
    durations.append(places[place]["Duration"])

minimum = min(durations)
maximum = max(durations)

for place in places:

    duration = places[place]["Duration"]

    if maximum == minimum:
        rating = 6
    else:
        rating = 1 + 5 * (
            duration - minimum
        ) / (
            maximum - minimum
        )

    places[place]["Duration rating"] = round(
        rating,
        2
    )

# MAIN PROGRAM

while True:

    print("\n********************************")
    print("       STUDY SPOT FINDER")
    print("********************************")

    print(
        "Note: Lower noise rating means a quieter place."
    )

    print("\n1. Find best study spot")
    print("2. View all places")
    print("3. View place details")
    print("4. Exit")

    choice = input(
        "\nEnter your choice: "
    )

    # ==================================
    # OPTION 1
    # ==================================

    if choice == "1":

        features = [
            "Noise",
            "Plug point",
            "Personal space",
            "Wifi",
            "Lighting",
            "Duration"
        ]

        weights = {}

        print("\nAvailable Features:")

        for feature in features:
            print("-", feature)

        try:

            num_features = int(
                input(
                    "\nHow many features do you want to rank? (1-6): "
                )
            )

            if num_features < 1 or num_features > 6:
                print(
                    "Please enter a number from 1 to 6."
                )
                continue

        except ValueError:

            print("Invalid input.")
            continue

        print(
            "\nRank your chosen features."
        )

        for rank in range(
            1,
            num_features + 1
        ):

            print(
                f"\nFeature Rank {rank}"
            )

            print(
                "\nAvailable Features:"
            )

            for feature in features:
                print(feature)

            answer = input(
                f"\nEnter feature for rank {rank}: "
            )

            found = False

            for feature in features:

                if (
                    answer.lower()
                    ==
                    feature.lower()
                ):

                    weights[feature] = (
                        num_features + 1 - rank
                    )

                    features.remove(feature)

                    found = True
                    break

            if not found:

                print(
                    "Invalid feature."
                )

                weights = {}
                break

        if len(weights) != num_features:
            continue

        # SCORE CALCULATION

        scores = {}

        for place in places:

            score = 0

            for feature in weights:

                if feature == "Noise":

                    quietness = (
                        7 - places[place]["Noise"]
                    )

                    score += (
                        quietness
                        * weights[feature]
                    )

                elif feature == "Duration":

                    score += (
                        places[place]["Duration rating"]
                        * weights[feature]
                    )

                else:

                    score += (
                        places[place][feature]
                        * weights[feature]
                    )

            scores[place] = score

        sorted_places = sorted(
            scores,
            key=scores.get,
            reverse=True
        )

        maximum_score = (
            6 * sum(weights.values())
        )

        print("\n==========================")
        print("   RECOMMENDED PLACES")
        print("==========================")

        top_places = []

        for i in range(3):

            place = sorted_places[i]

            top_places.append(
                place
            )

            compatibility = (
                scores[place]
                /
                maximum_score
            ) * 100

            print(
                f"\n{i + 1}. {place}"
            )

            print(
                "Compatibility:",
                round(
                    compatibility,
                    2
                ),
                "%"
            )

            print(
                "Maximum duration:",
                places[place]["Duration"],
                "hours"
            )

        # ==========================
        # DISTANCE FEATURE
        # ==========================

        show_distance = input(
            "\nWould you like to see distances? (yes/no): "
        ).lower()

        if show_distance == "yes":

            print(
                "\nAvailable Current Locations:"
            )
            print("PRP")
            print("SJT")
            print("SMV")
            print("TT")

            current_location = input(
                "\nEnter your current location: "
            ).upper()

            if current_location not in [
                "PRP",
                "SJT",
                "SMV",
                "TT"
            ]:

                print(
                    "Invalid location."
                )

            else:

                hostel_choice = None

                hostel_needed = False

                for place in top_places:

                    if place in [
                        "Hostel room",
                        "Hostel Dormitory"
                    ]:

                        hostel_needed = True

                if hostel_needed:

                    print(
                        "\nAvailable Hostel Blocks:"
                    )

                    print("A")
                    print("F")
                    print("G")
                    print("S")

                    hostel_choice = input(
                        "\nEnter your hostel block: "
                    ).upper()

                print(
                    "\nDistance Information"
                )

                print(
                    "------------------------"
                )

                for place in top_places:

                    if place in [
                        "Hostel room",
                        "Hostel Dormitory"
                    ]:

                        if (
                            hostel_choice
                            in
                            hostel_block
                        ):

                            print(
                                place,
                                ":",
                                hostel_block[
                                    hostel_choice
                                ][
                                    current_location
                                ]
                            )

                        else:

                            print(
                                place,
                                ": Invalid hostel block"
                            )

                    else:

                        print(
                            place,
                            ":",
                            place_distance[
                                place
                            ][
                                current_location
                            ]
                        )

    # ==================================
    # OPTION 3
    # ==================================

    elif choice == "3":

        print(
            "\n******** ALL STUDY PLACES ********"
        )

        for place in places:

            print(
                "\n" + place
            )

            print(
                "Noise:",
                places[place]["Noise"],
                "/6"
            )

            print(
                "Plug Point:",
                places[place]["Plug point"],
                "/6"
            )

            print(
                "Personal Space:",
                places[place]["Personal space"],
                "/6"
            )

            print(
                "Wifi:",
                places[place]["Wifi"],
                "/6"
            )

            print(
                "Lighting:",
                places[place]["Lighting"],
                "/6"
            )

            print(
                "Duration:",
                places[place]["Duration"],
                "hours"
            )

    # ==================================
    # OPTION 2
    # ==================================

    elif choice == "2":

        print(
            "\nChoose a Study Spot:"
        )

        place_names = list(
            places.keys()
        )

        for i in range(
            len(place_names)
        ):

            print(
                i + 1,
                ".",
                place_names[i]
            )

        pch = input(
            "\nEnter your choice: "
        )

        if (
            pch.isdigit()
            and
            1 <= int(pch)
            <= len(place_names)
        ):

            place = place_names[
                int(pch) - 1
            ]

            print(
                "\n-----------------------"
            )

            print(place)

            print(
                "-----------------------"
            )

            print(
                "Noise:",
                places[place]["Noise"]
            )

            print(
                "Plug Point:",
                places[place]["Plug point"]
            )

            print(
                "Personal Space:",
                places[place]["Personal space"]
            )

            print(
                "Wifi:",
                places[place]["Wifi"]
            )

            print(
                "Lighting:",
                places[place]["Lighting"]
            )

            print(
                "Duration:",
                places[place]["Duration"],
                "hours"
            )

            print(
                "\nAdditional Details:"
            )

            if place in place_details:

                for detail in place_details[
                    place
                ]:

                    print(
                        detail + ":",
                        place_details[
                            place
                        ][
                            detail
                        ]
                    )

            else:

                print(
                    "Details unavailable."
                )

        else:

            print(
                "Invalid choice."
            )

    # ==================================
    # OPTION 4
    # ==================================

    elif choice == "4":

        print(
            "\nThank you for using Study Spot Finder!"
        )

        break

    else:

        print(
            "\nInvalid choice."
        )
