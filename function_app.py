import logging
import azure.functions as func
import stockAPP as stock

app = func.FunctionApp()

@app.timer_trigger(schedule="0 0 0/12 * * *", arg_name="myTimer", run_on_startup=False,
              use_monitor=False) 
def timer_trigger(myTimer: func.TimerRequest) -> None:
    if myTimer.past_due:
        logging.info('The timer is past due!')

    logging.info('1.0.1 timer function executed.')
    stock.main()