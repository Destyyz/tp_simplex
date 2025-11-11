import csv
import matplotlib
import matplotlib.pyplot as plt
matplotlib.use('Agg')  # Pour l'écrire dans un png

def graphe() :
    dates = []
    demand = []

    with open("district_heating_apartment-summary.csv", newline='') as f:
        reader = csv.reader(f)
        _ = next(reader)  
        for row in reader:
            date = row[0]
            mean_val = row[4]
            if mean_val != '' and float(mean_val) > 0:
                dates.append(date)
                demand.append(float(mean_val))

    dates_pour_tick = [dates[i] for i in range(0, len(dates), 100)] 
    # Pour avoir une date toute les 1000 données car sinon trop remplie
    etiquettes_dates = [d[:10] for d in dates_pour_tick]
    # Pour enlever la deuxiéme partie d'une dates
    plt.figure(figsize=(14,6))
    plt.plot(dates, demand, marker='.', linestyle='-', markersize=2, label='Consommation')
    plt.xlabel('Date')
    plt.ylabel('Consommation moyenne')
    plt.title('Consommation d’électricité')
    plt.xticks(dates_pour_tick, etiquettes_dates, rotation=40, ha='right', fontsize=8)
    plt.savefig("graph.png")
    print("Graphique sauvegardé dans graph.png")

if __name__ == "__main__":
    graphe()