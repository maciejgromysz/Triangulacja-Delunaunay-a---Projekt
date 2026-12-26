import matplotlib.pyplot as plt
import matplotlib.animation as animation
from IPython.display import Image
import os


class Plot:
    @staticmethod
    def __build_plot(plot_data, data):
        fig, ax = plt.subplots()
        ax.set_xlabel('x')
        ax.set_ylabel('y')

        if 'title' in plot_data:
            ax.set_title(plot_data['title'])
        if 'grid' in plot_data:
            ax.grid()

        for figure in data:
            if not figure.to_be_removed:
                figure.draw(ax)

        if 'axis_equal' in plot_data:
            ax.axis('equal')
        else:
            ax.autoscale()

        return fig, ax

    @staticmethod
    def __build_gif(plot_data, data, interval):
        fig, ax = plt.subplots()
        artists = []
        
        frames = [ax.set_xlabel('x'), ax.set_ylabel('y')]
        '''artists.append(frames[:])'''

        if 'title' in plot_data:
            ax.set_title(plot_data['title'])
        if 'grid' in plot_data:
            ax.grid()

        for figure in data:
            if figure.to_be_removed and figure.artist:
                first = frames.index(figure.artist[0])
                last = frames.index(figure.artist[-1])
                figure.artist = None
                frames = frames[:first] + frames[last+1:]
            else:
                artist = figure.draw(ax)
                figure.artist = artist
                frames.extend(artist)
            artists.append(frames[:])
                
        if 'axis_equal' in plot_data:
            ax.axis('equal')
        else:
            ax.autoscale()
            
        #return animation.ArtistAnimation(fig=fig, artists=artists, interval=interval, blit=True)
        return animation.ArtistAnimation(
            fig=fig,
            artists=artists,
            interval=500,
            blit=False,
            repeat=True
        )

    @staticmethod
    def show(plot_data, data):
        fig, _ = Plot.__build_plot(plot_data, data)
        #fig.show(warn=False) zamienione zeby utrzymywal okno
        plt.show(block = True)

    @staticmethod
    def save(plot_data, data, filename):
        fig, _ = Plot.__build_plot(plot_data, data)
        fig.savefig(filename)
        plt.close()

    @staticmethod
    def show_gif(plot_data, data, interval):
        anim = Plot.__build_gif(plot_data, data, interval)
        plt.show(block=True)
        return anim
    #podmieniona zeby wyswietlac na macu
    ''' def show_gif(plot_data, data, interval):
        Plot.save_gif(plot_data, data, interval,
                      f'{__file__}.__tmp_animation_holder__')
        plt.close()
        gif = Image(f'{__file__}.__tmp_animation_holder__.gif')
        os.remove(f'{__file__}.__tmp_animation_holder__.gif')
        return gif'''

    @staticmethod
    def get_points_from_mouse():
        fig, ax = plt.subplots()

        ax.set_xlim(-10, 10)
        ax.set_ylim(-10, 10)
        ax.set_aspect('equal')
        ax.grid(True)

        print("Klikaj lewym przyciskiem myszy, aby dodawać punkty.")
        print("Naciśnij Enter, aby zakończyć.")

        points = plt.ginput(n=-1, timeout=0, show_clicks=True)

        plt.close(fig)

        return points

    @staticmethod
    def save_gif(plot_data, data, interval, filename):
        anim = Plot.__build_gif(plot_data, data, interval)
        anim.save(filename=f'{filename}.gif', writer='pillow')
        plt.close()

