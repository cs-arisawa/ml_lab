import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from abc import ABC, abstractmethod


def create_plotter(dim=2):
    if dim == 2:
        return plotter_2d()
    elif dim == 3:
        return plotter_3d()
    else:
        raise ValueError("Dimension must be 2 or 3.")


class plotter(ABC):
    @abstractmethod
    def set_plotter(self, *args):
        pass

    @abstractmethod
    def plot_vector(self, *args):
        pass


class plotter_2d(plotter):
    def set_plotter(
        self,
        figsize=(5, 5),
        xlim=(-1, 4),
        ylim=(-1, 4),
        grid=True,
        xlabel=None,
        ylabel=None,
        title=None,
    ):
        plt.figure(figsize=figsize)
        plt.xlim(*xlim)
        plt.ylim(*ylim)
        plt.grid(grid)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.title(title)

    def plot_vector(self, vectors, origins=None, colors=None):
        vectors = np.array(vectors)
        n = vectors.shape[0]

        if origins is None:
            origins = np.zeros_like(vectors)
        else:
            origins = np.array(origins)

        if colors is None:
            colors = ["r"] * n

        for i in range(n):
            plt.quiver(
                *origins[i],
                *vectors[i],
                angles="xy",
                scale_units="xy",
                scale=1,
                color=colors[i]
            )

        plt.show()


class plotter_3d(plotter):
    def set_plotter(
        self,
        figsize=(5, 5),
        xlim=(-1, 4),
        ylim=(-1, 4),
        zlim=(-1, 4),
        grid=True,
        xlabel=None,
        ylabel=None,
        zlabel=None,
        title=None,
    ):
        fig = plt.figure(figsize=figsize)
        self.ax = fig.add_subplot(111, projection="3d")
        self.ax.set_xlim(*xlim)
        self.ax.set_ylim(*ylim)
        self.ax.set_zlim(*zlim)
        self.ax.grid(grid)
        self.ax.set_xlabel(xlabel)
        self.ax.set_ylabel(ylabel)
        self.ax.set_zlabel(zlabel)
        self.ax.set_title(title)

    def plot_vector(self, vectors, origins=None, colors=None):
        vectors = np.array(vectors)
        n = vectors.shape[0]

        if origins is None:
            origins = np.zeros_like(vectors)
        else:
            origins = np.array(origins)

        if colors is None:
            colors = ["r"] * n

        for i in range(n):
            self.ax.quiver(*origins[i], *vectors[i], color=colors[i])

        plt.show()


# Example usage:
if __name__ == "__main__":
    # 2D Plotter Example
    p2d = create_plotter(2)
    p2d.set_plotter(xlim=(-2, 5), ylim=(-2, 5), title="2D Vector Plot")
    p2d.plot_vector(
        vectors=[[2, 3], [1, -1]], origins=[[0, 0], [1, 1]], colors=["b", "g"]
    )

    # 3D Plotter Example
    p3d = create_plotter(3)
    p3d.set_plotter(xlim=(-2, 5), ylim=(-2, 5), zlim=(-2, 5), title="3D Vector Plot")
    p3d.plot_vector(
        vectors=[[2, 3, 1], [1, -1, 2]],
        origins=[[0, 0, 0], [1, 1, 1]],
        colors=["r", "m"],
    )
