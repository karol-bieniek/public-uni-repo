from matplotlib import pyplot as plt

def make_plot(history_total_reward, history_is_success, history_steps_to_finish, epochs):
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))

    axes[0].plot(epochs, history_total_reward)
    axes[0].set_xlabel("Episode")
    axes[0].set_ylabel("Reward")
    axes[0].set_title("Reward history")
    axes[0].grid(True)

    axes[1].plot(epochs, history_steps_to_finish)
    axes[1].set_xlabel("Episode")
    axes[1].set_ylabel("Steps")
    axes[1].set_title("Steps history")
    axes[1].grid(True)

    axes[2].scatter(epochs, history_is_success)
    axes[2].set_xlabel("Episode")
    axes[2].set_ylabel("Success")
    axes[2].set_title("Success history")
    axes[2].grid(True)

    plt.tight_layout()
    plt.show()

