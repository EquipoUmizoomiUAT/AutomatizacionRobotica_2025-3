class program {
	void turnRight(){
    	turnleft();
        turnleft();
        turnleft();
    }
    
    void eat3Beepers(){
    	if(nextToABeeper){ // Hay +1 beepers
        	pickbeeper();
            if(nextToABeeper){ // Hay +2 beepers
            	pickbeeper();
                if(nextToABeeper){ // Hay +3 beepers
                	pickbeeper();
                    if(nextToABeeper){ //Hay +3 beepers
                    	putbeeper();
                        putbeeper();
                        putbeeper();
                    }
                } else {
                	putbeeper();
                    putbeeper();
                }
            } else {
            	putbeeper();
            }
        }
    }

	void search(){
    	while(frontIsClear){
        	eat3Beepers();
            move();
        }
        eat3Beepers();
        if(facingNorth){
        	turnRight();
            move();
            turnRight();
            search();
        } else {
        	if(frontIsBlocked&&leftIsBlocked){
            	turnoff();
            } else {
            	turnleft();
            	move();
            	turnleft();
            	search();
            }
        }
    }

    program () {
        search();
    }
}