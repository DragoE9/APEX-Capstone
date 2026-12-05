import pandas
import matplotlib.pyplot as plotter
import matplotlib.colors as col

data = pandas.read_excel("Tower Profiles.xlsx",sheet_name=None)

for key, sheet in data.items():
    profile = sheet.dropna(axis=1,how='any').drop(0,axis=0)
    #plot the temperature profile
    fig, ax = plotter.subplots()
    ax.plot(profile["T"])
    ax.set_xlabel("Stage")
    ax.set_ylabel("Temperature (C)")
    ax.set_title(f"{key} Temperature Profile")
    ax.grid()
    ax.xaxis.set_major_locator(plotter.MaxNLocator(integer=True))
    plotter.show()
    #Composition Profile Plots
    fig, ax = plotter.subplots()
    V_comps = [name for name in profile.columns if name[0] == "V" and name[-1] != "w"]
    V_cmap = col.LinearSegmentedColormap.from_list("V_cmap",["green","blue"],N=len(V_comps))
    L_comps = [name for name in profile.columns if name[0] == "L" and name[-1] != "w"]
    L_cmap = col.LinearSegmentedColormap.from_list("L_cmap",["pink","orange"],N=len(L_comps))
    for i, comp in enumerate(V_comps):
        if profile[comp].sum() < 1e-3:
            continue
        ax.plot(profile[comp],label=comp,color=V_cmap(i/len(V_comps)))
        ax.annotate(comp,xy=(len(profile[comp]),profile[comp].iloc[-1]),xytext=(5,5),textcoords="offset points",color=V_cmap(i/len(V_comps)))
    for i, comp in enumerate(L_comps):
        if profile[comp].sum() < 1e-3:
            continue
        ax.plot(profile[comp],label=comp,color=L_cmap(i/len(L_comps)))
        ax.annotate(comp,xy=(len(profile[comp]),profile[comp].iloc[-1]),xytext=(5,5),textcoords="offset points",color=L_cmap(i/len(L_comps)))
    ax.set_xlabel("Stage")
    ax.set_ylabel("Mole Fraction")
    ax.set_title(f"{key} Composition Profile")
    ax.grid()
    ax.xaxis.set_major_locator(plotter.MaxNLocator(integer=True))
    ax.xaxis.set_major_locator(plotter.MaxNLocator(integer=True))
    plotter.show()