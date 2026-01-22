public class Paladin extends Knight {
	public Paladin(int baseHp, int wp) {
		super(baseHp, wp);
	}

	@Override
	public double getCombatScore() {
		int baseHp = getBaseHp();
		int n =Utility.isFibonacci(baseHp);
		if(n>2){
			return 1000+n;
		}
		else{
			return baseHp*3.0;
		}
	}
	
	
}
