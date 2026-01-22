package com.myproject;

import java.util.*;

public class StockFeeder {
    private List<Stock> stockList = new ArrayList<>();
    private Map<String, List<StockViewer>> viewers = new HashMap<>();
    private static StockFeeder instance = null;

    // TODO: Implement Singleton pattern
    private StockFeeder() {}

    public static StockFeeder getInstance() {
        // TODO: Implement Singleton logic
        if(instance == null){
            instance = new StockFeeder();
        }
        return instance;
        // return null;
    }

    public void addStock(Stock stock) {
        // TODO: Implement adding a stock to stockList
        if (stock == null) return;
        for (int i = 0; i < stockList.size(); i++) {
            if (stockList.get(i).getCode().equals(stock.getCode())) {
                stockList.set(i, stock); 
                return;
            }
        }
        stockList.add(stock);
    }

    public void registerViewer(String code, StockViewer stockViewer) {
        // TODO: Implement registration logic, including checking stock existence
        if (!stockList.stream().anyMatch(stock -> stock.getCode().equals(code))) {
            Logger.errorRegister(code);
            return;
        }
        List<StockViewer> viewerList = viewers.computeIfAbsent(code, k -> new ArrayList<>());
        String viewerType = stockViewer.getClass().getSimpleName();
        for (StockViewer v : viewerList) {
            if (v.getClass().getSimpleName().equals(viewerType)) {
                Logger.errorRegister(code);
                return;
            }
        }
        viewerList.add(stockViewer);
    }    

    public void unregisterViewer(String code, StockViewer stockViewer) {
        // TODO: Implement unregister logic, including error logging
        if (code == null || stockViewer == null) { 
            Logger.errorUnregister(code == null ? "null" : code);
            return;
        }
        List<StockViewer> viewerList = viewers.get(code);
        if(viewerList==null || !viewerList.contains(stockViewer)){
            Logger.errorUnregister(code);
            return;
        }
        viewerList.remove(stockViewer);
    }

    public void notify(StockPrice stockPrice) {
        // TODO: Implement notifying registered viewers about price updates
        List<StockViewer> viewerList = viewers.get(stockPrice.getCode());
        if(viewerList != null){
            for (StockViewer viewer : viewerList) {
                viewer.onUpdate(stockPrice);
            }
        }
    }
}
