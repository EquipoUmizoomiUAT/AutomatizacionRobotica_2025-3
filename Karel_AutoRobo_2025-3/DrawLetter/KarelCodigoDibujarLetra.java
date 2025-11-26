class program {
	void turnRight(){
    	turnleft();
        turnleft();
        turnleft();
    }
    
    void eatBeepers(){
    	while(nextToABeeper){
        	pickbeeper();
        }
    }
    
    void drawLetter(){
    	iterate(2){
        turnleft();
        move();
        }
        turnRight();
        iterate(3){
        	iterate(6){
            	putbeeper();
            	move();
            }
            turnleft();
        }
        iterate(2){
        	iterate(3){
            	putbeeper();
                move();
            }
            turnleft();
        }
        turnoff();
    }

	void search(){
    	while(frontIsClear){
        	eatBeepers();
            move();
        }
        eatBeepers();
        if(facingNorth){
        	turnRight();
            move();
            turnRight();
            search();
        } else {
        	if(frontIsBlocked&&leftIsBlocked){
            	turnleft();
                turnleft();
                while(frontIsClear){
                	move();
                }
                drawLetter();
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
        turnoff();
    }
}