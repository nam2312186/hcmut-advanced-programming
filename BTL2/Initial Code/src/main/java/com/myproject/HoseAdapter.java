package com.myproject;

import java.util.List;
import java.util.ArrayList;

public class HoseAdapter implements PriceFetcher {
    private HosePriceFetchLib hoseLib;
    private List<String> stockCodes;
 
    public HoseAdapter(HosePriceFetchLib hoseLib, List<String> stockCodes) {
        // TODO: Implement constructor
        this.hoseLib = hoseLib ;
        this .stockCodes = stockCodes ;
    }

    @Override
    public List<StockPrice> fetch() {
        // TODO: Fetch stock data and convert it to StockPrice list
        List<StockPrice> stockPrices = new ArrayList<>();
        List<HoseData> hoseDataList = hoseLib.getPrices(stockCodes);
        if (hoseDataList != null) {
            for (HoseData hoseData : hoseDataList) {
                StockPrice stockPrice = convertToStockPrice(hoseData);
                if (stockPrice != null) { 
                    stockPrices.add(stockPrice);
                }
        }
    }
    return stockPrices;
        // return null;
    }

    private StockPrice convertToStockPrice(HoseData hoseData) {
        // TODO: Convert HoseData to StockPrice
        if(hoseData != null){
            return new StockPrice(hoseData.getStockCode(), hoseData.getPrice(), hoseData.getVolume(), hoseData.getTimestamp());
        }
        return null;
    }
}
