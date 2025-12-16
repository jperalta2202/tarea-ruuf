from typing import List, Tuple, Dict
import json


def calculate_panels(panel_width: int, panel_height: int, 
                    roof_width: int, roof_height: int) -> int:
    
    # Implementa acá tu solución

    #todos orientados hacia un lado
    max_horizontally_1 = roof_width // panel_width
    max_vertically_1 = roof_height // panel_height
    total_1 = max_horizontally_1 * max_vertically_1

    #todos orientados hacia el otro lado
    max_horizontally_2 = roof_width // panel_height
    max_vertically_2 = roof_height // panel_width
    total_2 = max_horizontally_2 * max_vertically_2

    max_panels = max(total_1, total_2)

    #alternando paneles hacia un lado y hacia el otro
    #tomo una de las orientaciones, y voy sacando paneles 
    # e intento meter la mayor cantidad de paneles en la otra orientación 

    for i in range(max_horizontally_1 + 1):

        horizontal_space_used = i * panel_width
        remaining_width = roof_width - horizontal_space_used

        max_vertically_alternate = roof_height // panel_width
        max_horizontally_alternate = remaining_width // panel_height

        total_alternate = (i * max_vertically_1) + (max_horizontally_alternate * max_vertically_alternate)
        max_panels = max(max_panels, total_alternate)


    for i in range(max_horizontally_2 + 1):

        horizontal_space_used = i * panel_height
        remaining_width = roof_width - horizontal_space_used

        max_vertically_alternate = roof_height // panel_height
        max_horizontally_alternate = remaining_width // panel_width

        total_alternate = (i * max_vertically_2) + (max_horizontally_alternate * max_vertically_alternate)
        max_panels = max(max_panels, total_alternate)

    for i in range(max_vertically_1 + 1):

        vertical_space_used = i * panel_height
        remaining_height = roof_height - vertical_space_used

        max_horizontally_alternate = roof_width // panel_height
        max_vertically_alternate = remaining_height // panel_width

        total_alternate = (i * max_horizontally_1) + (max_horizontally_alternate * max_vertically_alternate)
        max_panels = max(max_panels, total_alternate)

    for i in range(max_vertically_2 + 1):

        vertical_space_used = i * panel_width
        remaining_height = roof_height - vertical_space_used

        max_horizontally_alternate = roof_width // panel_width
        max_vertically_alternate = remaining_height // panel_height

        total_alternate = (i * max_horizontally_2) + (max_horizontally_alternate * max_vertically_alternate)
        max_panels = max(max_panels, total_alternate)

    return max_panels


def run_tests() -> None:
    with open('test_cases.json', 'r') as f:
        data = json.load(f)
        test_cases: List[Dict[str, int]] = [
            {
                "panel_w": test["panelW"],
                "panel_h": test["panelH"],
                "roof_w": test["roofW"],
                "roof_h": test["roofH"],
                "expected": test["expected"]
            }
            for test in data["testCases"]
        ]
    
    print("Corriendo tests:")
    print("-------------------")
    
    for i, test in enumerate(test_cases, 1):
        result = calculate_panels(
            test["panel_w"], test["panel_h"], 
            test["roof_w"], test["roof_h"]
        )
        passed = result == test["expected"]
        
        print(f"Test {i}:")
        print(f"  Panels: {test['panel_w']}x{test['panel_h']}, "
              f"Roof: {test['roof_w']}x{test['roof_h']}")
        print(f"  Expected: {test['expected']}, Got: {result}")
        print(f"  Status: {'✅ PASSED' if passed else '❌ FAILED'}\n")


def main() -> None:
    print("🐕 Wuuf wuuf wuuf 🐕")
    print("================================\n")
    
    run_tests()


if __name__ == "__main__":
    main()
