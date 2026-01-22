public class Knight extends Fighter {
    public Knight(int baseHp, int wp) {
        super(baseHp,wp);
    }

    @Override
    public double getCombatScore() {
        double score;
        if (Utility.isSquare(Battle.GROUND)) {
            score = getBaseHp() * 2.0;
        } else if (this.getWp() == 1) {
            score = getBaseHp();
        } else {
            score = getBaseHp() / 10.0;
        }
        return Math.min(score, 999.0);
    }
}

