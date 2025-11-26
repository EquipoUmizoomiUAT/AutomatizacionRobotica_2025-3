import random
import pygame
import time


def find_best_path():
    # Initialize Pygame
    pygame.init()

    # Define screen dimensions and colors
    SCREEN_WIDTH = 1200
    SCREEN_HEIGHT = 800
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pathfinding Visualization")

    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    BLUE = (0, 0, 255)
    GREEN = (0, 255, 0)

    # Fonts for text
    font = pygame.font.Font(None, 24)

    # 1. Generate the map
    map_of_nodes = []
    num_nodes = random.randrange(2, 10)
    for _ in range(num_nodes):
        num_paths = random.randrange(2, 9)
        map_of_nodes.append([random.randrange(1, 100) for _ in range(num_paths)])

    print("Generated Map:")
    for i, node in enumerate(map_of_nodes):
        print(f"Node {i}: {node}")

    # Calculate node positions for drawing
    node_radius = 20
    node_positions = []
    x_spacing = SCREEN_WIDTH // (num_nodes + 1)
    for i in range(num_nodes):
        y_options = [150, 300, 450, 600]
        y_pos = y_options[i % len(y_options)]
        node_positions.append((x_spacing * (i + 1), y_pos))

    # Helper function to draw the entire map
    def draw_map(best_path=None):
        screen.fill(WHITE)
        # Draw all paths and their weights
        for i in range(len(map_of_nodes) - 1):
            start_pos = node_positions[i]
            for j, weight in enumerate(map_of_nodes[i]):
                end_pos = node_positions[i + 1]

                # Adjust end position to fan out paths for clarity
                adjusted_end_pos = (end_pos[0], end_pos[1] + (j - len(map_of_nodes[i]) / 2 + 0.5) * 50)

                color = BLACK
                if best_path and best_path[i] == j:
                    color = RED

                pygame.draw.line(screen, color, start_pos, adjusted_end_pos, 2)

                # Draw path weight text
                mid_point = ((start_pos[0] + adjusted_end_pos[0]) // 2, (start_pos[1] + adjusted_end_pos[1]) // 2)
                text_surface = font.render(str(weight), True, BLACK)
                screen.blit(text_surface, mid_point)

        # Draw all nodes
        for i, pos in enumerate(node_positions):
            pygame.draw.circle(screen, BLUE, pos, node_radius)
            text_surface = font.render(f"Node {i}", True, WHITE)
            text_rect = text_surface.get_rect(center=pos)
            screen.blit(text_surface, text_rect)

        pygame.display.flip()

    # Helper function to animate movement along a path
    def animate_path(path_choices, path_color=GREEN):
        for i in range(len(path_choices)):
            start_pos = node_positions[i]

            # Find the correct end position based on the path choice
            end_pos = node_positions[i + 1]
            path_choice = path_choices[i]
            adjusted_end_pos = (end_pos[0], end_pos[1] + (path_choice - len(map_of_nodes[i]) / 2 + 0.5) * 50)

            # Animate the movement
            steps = 50
            for step in range(steps):
                # Check for QUIT event to close the window
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return

                t = step / steps
                current_x = start_pos[0] * (1 - t) + adjusted_end_pos[0] * t
                current_y = start_pos[1] * (1 - t) + adjusted_end_pos[1] * t

                draw_map()  # Redraw the static map
                pygame.draw.circle(screen, path_color, (int(current_x), int(current_y)), 10)
                pygame.display.flip()
                pygame.time.delay(10)  # Adjust delay for speed

    # --- Main Algorithm with Visualization ---

    # 2. Find an initial path to set the baseline
    draw_map()
    current_path = [random.randrange(0, len(map_of_nodes[i])) for i in range(len(map_of_nodes) - 1)]

    # Animate initial path finding
    animate_path(current_path)

    # Calculate score for the initial path
    best_score = sum(map_of_nodes[i][current_path[i]] for i in range(len(current_path)))
    best_path = current_path

    print("\n" + "=" * 30 + "\n")
    print("Initial Path Found:")
    print(f'Path: {best_path} -- Score: {best_score}')

    time.sleep(1)  # Pause to let user see the final path

    # 3. Iteratively try to find a better path
    print("\nSearching for a better path...")

    backtrack_position = len(best_path) - 1

    while backtrack_position >= 0:
        current_path = list(best_path)
        path_improved = False

        current_choice = current_path[backtrack_position]
        num_options = len(map_of_nodes[backtrack_position])

        next_choice = current_choice + 1

        while next_choice < num_options:
            test_path = current_path[:backtrack_position] + [next_choice]

            for i in range(backtrack_position + 1, len(map_of_nodes) - 1):
                test_path.append(random.randrange(0, len(map_of_nodes[i])))

            # Animate the test path with a different color (e.g., green)
            animate_path(test_path, GREEN)

            test_score = sum(map_of_nodes[i][test_path[i]] for i in range(len(test_path)))

            if test_score < best_score:
                best_score = test_score
                best_path = test_path
                print(f"Improvement found! New best score: {best_score}")
                print(f"New best path: {best_path}")
                path_improved = True

                # Highlight the new best path
                draw_map(best_path=best_path)
                pygame.display.flip()
                time.sleep(1)
                break

            next_choice += 1

        if path_improved:
            backtrack_position = len(best_path) - 1
        else:
            print("Backtracking...")
            backtrack_position -= 1

    print("\n" + "=" * 30 + "\n")
    print("No further improvements could be found.")
    print(f"Final best path: {best_path} with score: {best_score}")

    # Draw the final map with the best path highlighted in red
    draw_map(best_path=best_path)

    # Keep the window open until the user closes it
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()


# Run the function to see the result
find_best_path()