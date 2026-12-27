package org.psalmprax.bibleinmotion;

import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.speech.tts.Voice;
import android.webkit.JavascriptInterface;
import org.json.JSONArray;
import org.json.JSONObject;
import java.util.*;

/** Device-installed offline voices only; no network voices or cloud speech. */
public final class VoiceBridge {
    final MainActivity host;
    TextToSpeech tts;
    volatile boolean ready;
    volatile String catalog="[]";
    final Map<String,Voice> voices=new HashMap<>();
    VoiceBridge(MainActivity host){
        this.host=host;
        tts=new TextToSpeech(host,result->host.runOnUiThread(()->initialized(result)));
    }
    private void initialized(int status){
        if(status!=TextToSpeech.SUCCESS||tts==null)return;
        try{
            Set<Voice> all=tts.getVoices();JSONArray arr=new JSONArray();
            if(all!=null){
                List<Voice> sorted=new ArrayList<>(all);sorted.sort(Comparator.comparing(Voice::getName));
                for(Voice v:sorted)if(!v.isNetworkConnectionRequired()&&(v.getFeatures()==null||!v.getFeatures().contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED))){
                    JSONObject o=new JSONObject();o.put("name",v.getName());o.put("lang",v.getLocale().toLanguageTag());o.put("voiceURI",v.getName());o.put("localService",true);
                    arr.put(o);voices.put(v.getName(),v);
                }
            }
            catalog=arr.toString();
            tts.setOnUtteranceProgressListener(new UtteranceProgressListener(){
                @Override public void onStart(String id){event(id,"start",0);}
                @Override public void onDone(String id){event(id,"end",0);}
                @Override public void onError(String id){event(id,"error",0);}
                @Override public void onError(String id,int code){event(id,"error",0);}
                @Override public void onStop(String id,boolean interrupted){event(id,"error",0);}
                @Override public void onRangeStart(String id,int start,int end,int frame){event(id,"boundary",start);}
            });
            ready=true;host.js("window.BIMNativeSpeechRefresh&&window.BIMNativeSpeechRefresh()");
        }catch(Exception e){ready=false;}
    }
    private void event(String id,String type,int index){host.js("window.BIMNativeSpeechEvent&&window.BIMNativeSpeechEvent("+JSONObject.quote(id)+","+JSONObject.quote(type)+","+index+")");}
    @JavascriptInterface public String getVoices(){return catalog;}
    @JavascriptInterface public void speak(String id,String text,String voice,float rate){
        if(id==null||!id.matches("[0-9]{1,14}")||text==null||text.length()>TextToSpeech.getMaxSpeechInputLength()||text.isEmpty()){if(id!=null)event(id,"error",0);return;}
        host.runOnUiThread(()->{
            if(!ready||tts==null||!host.foreground()){event(id,"error",0);return;}
            Voice v=voices.get(voice);if(v==null||tts.setVoice(v)==TextToSpeech.ERROR){event(id,"error",0);return;}
            tts.setSpeechRate(Math.max(.5f,Math.min(1.7f,rate)));if(tts.speak(text,TextToSpeech.QUEUE_FLUSH,new Bundle(),id)==TextToSpeech.ERROR)event(id,"error",0);
        });
    }
    @JavascriptInterface public void cancel(){host.runOnUiThread(this::stop);}
    void stop(){if(tts!=null)try{tts.stop();}catch(RuntimeException ignored){}}
    void destroy(){ready=false;stop();if(tts!=null)tts.shutdown();tts=null;}
}
