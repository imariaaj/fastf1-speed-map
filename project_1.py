import sys
print("RUNNING FILE:", __file__)
print("PYTHON:", sys.executable)
import matplotlib as mpl
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.collections import LineCollection
import fastf1 as ff1

year = 2024
wknd = 9
ses = 'R'
driver = 'VER'
colormap = mpl.cm.plasma

#here
ff1.Cache.enable_cache("cache")
#done

session = ff1.get_session(year, "Saudi Arabian Grand Prix", ses)
session.load()
weekend = session.event

lap = session.laps.pick_drivers(driver).pick_fastest()

#here
print(lap["LapTime"])
#done

#here
tel= lap.get_telemetry()
x = tel["X"].to_numpy()
y = tel["Y"].to_numpy()
speed = tel["Speed"].to_numpy()
print("DEBUG: x len =", len(x), "y len =", len(y), "speed len =", len(speed))
#done

points = np.array([x, y]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)

fig, ax = plt.subplots(figsize=(12, 6.75))
fig.suptitle(f'{weekend.name} {year} - {driver} - Speed', size=24, y=0.97)

ax.plot(x, y, color='black', linestyle='-', linewidth=16, zorder=0)

norm = plt.Normalize(speed.min(), speed.max())
lc = LineCollection(segments, cmap=colormap, norm=norm, linestyle='-', linewidth=5)
lc.set_array(speed)
ax.add_collection(lc)

cbaxes  = fig.add_axes([0.25, 0.06, 0.05, 0.03])
normlegend = mpl.colors.Normalize(vmin=speed.min(), vmax=speed.max())
mpl.colorbar.ColorbarBase(cbaxes, norm=normlegend, cmap=colormap, orientation="horizontal", label="Speed (km/h)")

ax.axis('off')
plt.subplots_adjust(left=0.1, right=0.9, top=0.9, bottom=0.12)
plt.show()