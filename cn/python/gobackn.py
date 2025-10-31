import random

def go_back_n():
    total_frames = int(input("Enter number of frames to send: "))
    window_size = int(input("Enter window size: "))

    next_frame_to_send = 0
    ack_expected = 0

    while ack_expected < total_frames:
        print("\nSending frames:")

        # Send frames within the window
        for i in range(window_size):
            if next_frame_to_send < total_frames:
                print(f"Frame {next_frame_to_send + 1} sent.")
                next_frame_to_send += 1

        # Wait for acknowledgments
        for i in range(ack_expected, next_frame_to_send):
            frame_lost = random.randint(0, 9) < 2  # 20% chance of loss

            if frame_lost:
                print(f"Frame {i + 1} lost! Go back to frame {i + 1}")
                next_frame_to_send = i
                ack_expected = i
                break  # Retransmit from lost frame
            else:
                print(f"ACK for frame {i + 1} received.")
                ack_expected = i + 1

    print("\nAll frames sent successfully!")


if __name__ == "__main__":
    go_back_n()
