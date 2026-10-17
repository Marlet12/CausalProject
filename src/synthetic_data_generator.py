import numpy as np
from dowhy import gcm
from dowhy.utils.plotting import plot

# for ease of comparison, we will use the same random seed for all synthetic data generation
# also, the dataset will be structured in the same way as the real dataset

def generate_synthetic_data(n_samples=1000, random_state=42, return_model=False):

    # DoWhy's SciPy distributions use this NumPy seed for all random draws.
    np.random.seed(random_state)

    # Deliberately artificial causal equations. DoWhy builds the DAG.
    # Absurd confounder: pregnancies cause both age and insulin.
    # Parent expressions use the same rounding and bounds as the output below.
    model = gcm.create_causal_model_from_equations("""
        age = 20 + 3 * preg + norm(loc=0, scale=5)
        pedi = uniform(loc=0.05, scale=2.45)
        preg = randint(low=0, high=21)
        skin = 5 + 3 * preg + norm(loc=0, scale=3)
        mass = 60 - 0.5 * clip(rint(skin), 5, 80) + norm(loc=0, scale=2)
        insulin = 10 + 8 * clip(rint(age), 1, 100) + 8 * preg + norm(loc=0, scale=20)
        plas = 40 + 2 * round(clip(mass, 12, 65), 1) + 0.05 * clip(rint(insulin), 5, 900) + 5 * round(pedi, 3) + norm(loc=0, scale=10)
        diabetes = 0.1 * (clip(rint(plas), 40, 300) - 150) + logistic(loc=0, scale=1)
        pres = 55 + 40 * (diabetes > 0) + norm(loc=0, scale=4)
    """)
    df = gcm.draw_samples(model, num_samples=n_samples)

    # Use safe equation names, then restore the original CSV column names.
    df = df.rename(columns={'insulin': 'test', 'diabetes': 'class'})
    # Blood pressure already uses this same binary diabetes indicator.
    df['class'] = (df['class'] > 0).astype(int)

    limits = {
        'preg': (0, 20), 'plas': (40, 300), 'pres': (30, 150),
        'skin': (5, 80), 'test': (5, 900), 'mass': (12, 65),
        'pedi': (0.05, 2.5), 'age': (1, 100), 'class': (0, 1),
    }
    for column, (lower, upper) in limits.items():
        df[column] = df[column].clip(lower, upper)
        if column not in ['mass', 'pedi']:
            df[column] = df[column].round().astype(int)
        else:
            df[column] = df[column].round(1 if column == 'mass' else 3)

    # Keep the original column order
    columns = ['preg', 'plas', 'pres', 'skin', 'test', 'mass', 'pedi', 'age']
    df = df[columns + ['class']]

    return (df, model) if return_model else df


if __name__ == "__main__":
    df, model = generate_synthetic_data(n_samples=1000, random_state=42, return_model=True)

    df.to_csv('./data/synthetic-diabetes-data.csv', index=False, header=False)

    plot(model.graph, filename='./data/synthetic-causal-graph.png',
         display_plot=False, figure_size=(12, 6))
