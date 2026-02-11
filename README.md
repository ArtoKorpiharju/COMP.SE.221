## The application

The code fetched Fingrid's data on imbalance power between Finland and Sweden meaning the volume of power transmitted between the two countries. When the value is positive Fingrid has sold imbalance power to Sweden and when the value of imbalance power volume is negative Fingrid has bought imbalance power from Sweden. The data is displayed on a chart daily or weekly 

The volume of power equals to the difference between measured and commercial transmission between Finland and Sweden. The tradetypes of commercial flow include day ahead, intraday and trades between Fingrid and Svenska Kraftnät during the operational hour. When the value of imbalance power volume is positive Fingrid has sold imbalance power to Sweden. When the value of imbalance power volume is negative Fingrid has bought imbalance power from Sweden.

more info from: https://data.fingrid.fi/en/datasets/176

## API key

The API key can be acquired by registering to Fingrid Open Data portal. Detailed instructions can be found on Fingrid's website: https://data.fingrid.fi/en/instructions

## Installation

The program onlky requires downloading the python file Finland_Sweden_electricity_imbalance.py and running it using python with the required libraries installed as listed in requirements.txt.

## Example output

The program asks for 3 tings from the user which should look like:
Enter your Fingrad x-api-key: XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
Enter start date (YYYY-MM-DD): 2020-10-10
Enter end date (YYYY-MM-DD): 2020-10-20

after which it will request the data from Fingrid open portal print 'Success!' and display it using matplotlib. Should this fail it will print the error message and close the program.