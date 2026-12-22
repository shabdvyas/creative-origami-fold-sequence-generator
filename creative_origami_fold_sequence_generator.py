"""Origami fold sequence generator and model catalogue."""
import math, random
from dataclasses import dataclass, field

FOLD_TYPES = {
    "valley": "fold towards you, crease looks like a V valley",
    "mountain": "fold away from you, crease looks like a peak",
    "squash": "open a flap and flatten it symmetrically",
    "petal": "lift a flap up while folding side edges in",
    "reverse": "push a tip inside-out between layers",
    "sink": "push a point down into the model",
    "pleat": "alternating valley and mountain folds",
    "rabbit-ear": "fold a flap so it stands like an ear",
}

@dataclass
class Fold:
    kind: str
    instruction: str
    difficulty: int  # 1-5

@dataclass
class Model:
    name: str
    folds: list = field(default_factory=list)
    paper_cm: float = 15.0
    def total_difficulty(self):
        return sum(f.difficulty for f in self.folds)
    def level(self):
        score = self.total_difficulty()
        if score <= 12: return "Beginner"
        if score <= 25: return "Intermediate"
        return "Advanced"
    def estimated_minutes(self):
        return round(sum(0.6 + 0.5*f.difficulty for f in self.folds), 1)
    def crease_counts(self):
        counts = {}
        for f in self.folds: counts[f.kind] = counts.get(f.kind, 0) + 1
        return counts
    def final_size_cm(self):
        shrink = 0.92 ** len(self.folds)
        return round(self.paper_cm * shrink, 1)
    def instructions(self):
        lines = [f"{self.name} - {len(self.folds)} folds, {self.level()}, ~{self.estimated_minutes()} min, paper {self.paper_cm}cm"]
        for i, fold in enumerate(self.folds, 1):
            stars = "*" * fold.difficulty
            lines.append(f"  {i:2}. [{fold.kind:10}] {fold.instruction} ({stars})")
        return lines

def crane():
    return Model("Paper Crane (Orizuru)", [
        Fold("valley","Fold square in half diagonally, unfold",1),
        Fold("valley","Fold in half the other diagonal, unfold",1),
        Fold("squash","Collapse into preliminary base (small square)",3),
        Fold("valley","Kite-fold both lower edges to centre, repeat behind",2),
        Fold("petal","Petal-fold front flap upward",4),
        Fold("petal","Petal-fold back flap upward",4),
        Fold("valley","Fold lower edges to centre to narrow legs",2),
        Fold("reverse","Inside-reverse-fold one point for the head",4),
        Fold("valley","Fold wings down on both sides",2),
        Fold("mountain","Pull tail and neck apart to inflate body",3),
    ], paper_cm=15)

def frog():
    return Model("Jumping Frog", [
        Fold("valley","Fold in half horizontally, unfold",1),
        Fold("valley","Fold top corners to centre (waterbomb base)",2),
        Fold("squash","Squash-fold the triangle flat",2),
        Fold("valley","Fold lower corners up to the top point",2),
        Fold("valley","Fold side points outward for front legs",2),
        Fold("mountain","Flip over, fold sides to centre",1),
        Fold("pleat","Pleat-fold the bottom to make the spring",3),
        Fold("valley","Fold bottom edge up and tuck",2),
    ], paper_cm=15)

def boat():
    return Model("Paper Boat", [
        Fold("valley","Fold rectangle in half",1),
        Fold("valley","Fold top corners to centre line",1),
        Fold("valley","Fold bottom flaps up on both sides",1),
        Fold("squash","Open and squash into a square (diamond)",2),
        Fold("valley","Fold lower points up, both sides",1),
        Fold("squash","Squash into square again",2),
        Fold("valley","Pull top points apart to open the boat",2),
    ], paper_cm=20)

def generate_custom(rng, name="Mystery Model", fold_count=9):
    kinds = list(FOLD_TYPES)
    targets = ["top corner","left edge","right flap","centre point","lower tip","upper layer"]
    folds = []
    for _ in range(fold_count):
        kind = rng.choice(kinds)
        folds.append(Fold(kind, f"{kind.title()}-fold the {rng.choice(targets)}", rng.randint(1, 5)))
    return Model(name, folds, paper_cm=rng.choice([10, 15, 20, 25]))

def paper_area(model):
    return round(model.paper_cm ** 2, 1)

def main():
    print("=== fold type glossary ===")
    for kind, meaning in FOLD_TYPES.items():
        print(f"  {kind:11} {meaning}")
    models = [boat(), frog(), crane()]
    for model in models:
        print()
        for line in model.instructions(): print(line)
        print(f"  creases: {model.crease_counts()} final size ~{model.final_size_cm()}cm paper area {paper_area(model)}cm^2")
    print("\n=== models ranked by difficulty ===")
    for model in sorted(models, key=lambda m: m.total_difficulty()):
        print(f"  {model.name:22} score={model.total_difficulty():3} {model.level():13} ~{model.estimated_minutes()} min")
    print("\n=== seeded custom models ===")
    rng = random.Random(31)
    for i in range(3):
        custom = generate_custom(rng, name=f"Custom Creature {i+1}", fold_count=rng.randint(7, 13))
        print()
        for line in custom.instructions(): print(line)
        print(f"  creases: {custom.crease_counts()}")
    print("\nGolden ratio paper check: a kami sheet is square, ratio 1:1;")
    print(f"  A4 ratio is 1:{math.sqrt(2):.3f} - trim it square before folding")

if __name__ == "__main__":
    main()
