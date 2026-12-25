
class Solution {
    public int carFleet(int target, int[] position, int[] speed) {
        int fleets = position.length;

        List<List<Integer>> cars = new ArrayList<>(); 

        for (int i = 0; i< position.length; i++ ){
            cars.add(List.of(position[i], speed[i]));
        }

        cars.sort((a, b) -> Integer.compare(b.get(0), a.get(0)));

        double prev = (double) (target - cars.get(0).get(0)) / cars.get(0).get(1);
        for(int i = 1; i<position.length; i++){
            double thisCar = (double) (target - cars.get(i).get(0)) / cars.get(i).get(1);
            if (thisCar <= prev){
                fleets -= 1;
            } 
            else{prev = thisCar;}

                
        }

        return fleets;
    }  
        
    
}
