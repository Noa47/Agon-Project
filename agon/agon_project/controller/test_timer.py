from agon_project.controller.timer import Timer
import time

def test_timer():
    # Create a Timer instance with 1 minute per player for quick testing
    timer = Timer(20)

    # Start the timer in a separate thread
    timer.start_timer_thread()

    # Simulate a game where turns are switched every 10 seconds
    try:
        for _ in range(4):  # Run for 12 iterations (12 * 10 seconds = 2 minutes)
            timer.display_time()  # Display the current time
            time.sleep(3)  # Wait for 10 seconds
            timer.switch_turn()  # Switch the turn
            print(f"Turn switched to: {timer.current_turn}")

            # Check if the game is over
            if timer.game_over:
                print(f"Game over! Loser: {timer.return_winner()}")
                break
        timer.restart()
        timer.display_time()
        timer.start_timer_thread()
        time.sleep(5)
        timer.display_time()


    except KeyboardInterrupt:
        print("Test interrupted by user.")
    finally:
        timer.game_over = True  # Ensure the timer stops

if __name__ == "__main__":
    test_timer()