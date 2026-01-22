package com.myproject;

import java.util.HashMap;
import java.util.Map;

public class StockAlertView implements StockViewer {
    private double alertThresholdHigh;
    private double alertThresholdLow;
    private Map<String, Double> lastAlertedPrices = new HashMap<>(); // TODO: Stores last alerted price per stock

    public StockAlertView(double highThreshold, double lowThreshold) {
        // TODO: Implement constructor
        this.alertThresholdHigh = highThreshold;
        this.alertThresholdLow = lowThreshold;
    }

    @Override
    public void onUpdate(StockPrice stockPrice) {
        // TODO: Implement alert logic based on threshold conditions
        if (stockPrice == null) return;
        String stockCode = stockPrice.getCode();
        double price = stockPrice.getAvgPrice();
        Double lastPrice = lastAlertedPrices.get(stockCode);

        if (price >= alertThresholdHigh || price <= alertThresholdLow) {
            if (lastPrice == null || price != lastPrice) {
                if (price >= alertThresholdHigh) {
                    alertAbove(stockCode, price);
                } else if (price <= alertThresholdLow) {
                    alertBelow(stockCode, price);
                }
                lastAlertedPrices.put(stockCode, price);
            }
        }
    }

    private void alertAbove(String stockCode, double price) {
        // TODO: Call Logger to log the alert
        Logger.logAlert(stockCode, price);
        // Logger.notImplementedYet("alertAbove");
    }

    private void alertBelow(String stockCode, double price) {
        // TODO: Call Logger to log the alert
        Logger.logAlert(stockCode, price);
        // Logger.notImplementedYet("alertBelow");
    }
}
