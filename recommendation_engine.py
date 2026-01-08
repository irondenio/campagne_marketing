def generate_recommendations(row):
    if row["roi"] < 0:
        return "Arrêter ou revoir la campagne"
    elif row["cpa"] > 100:
        return "Optimiser le ciblage ou la landing page"
    elif row["taux_conversion"] > 0.05:
        return "Augmenter le budget"
    else:
        return "Surveillance normale"
