package org.psalmprax.bibleinmotion;

import android.Manifest;
import android.app.Activity;
import android.os.Bundle;
import android.content.Intent;
import android.content.ActivityNotFoundException;
import android.content.pm.PackageManager;
import android.content.res.AssetFileDescriptor;
import android.net.Uri;
import android.view.View;
import android.util.Log;
import android.view.WindowManager;
import android.webkit.*;
import android.widget.Toast;
import java.io.ByteArrayInputStream;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Locale;

public class MainActivity extends Activity {
    private static final String HOST="appassets.androidplatform.net";
    private static final String START="https://"+HOST+"/assets/index.html";
    private static final String OFFLINE_LOG="BibleOfflineWeb";
    private static final int MIC_CODE=412,OPEN_CODE=413;
    private WebView view;
    private VoiceBridge voice;
    private FileBridge files;
    private PermissionRequest mic;
    private ValueCallback<Uri[]> chooser;
    private boolean foreground,cinema,keepScreen,exiting,openCinema;
    private View videoView;
    private WebChromeClient.CustomViewCallback videoCallback;
    private static boolean origin(Uri u){return u!=null&&"https".equals(u.getScheme())&&HOST.equals(u.getHost())&&u.getPort()==-1&&u.getUserInfo()==null;}
    private static boolean local(Uri u){return origin(u)&&u.getPath()!=null&&u.getPath().startsWith("/assets/");}
    boolean foreground(){return foreground&&!exiting;}
    void notice(String t){runOnUiThread(()->{if(!isFinishing())Toast.makeText(this,t,Toast.LENGTH_LONG).show();});}
    void js(String script){runOnUiThread(()->{if(view!=null&&!exiting)view.evaluateJavascript(script,null);});}
    private static String mime(String p){
        String v=p.toLowerCase(Locale.ROOT);
        if(v.endsWith(".html"))return "text/html";if(v.endsWith(".js"))return "application/javascript";
        if(v.endsWith(".json"))return "application/json";if(v.endsWith(".webp"))return "image/webp";
        if(v.endsWith(".css"))return "text/css";if(v.endsWith(".png"))return "image/png";
        if(v.endsWith(".jpg")||v.endsWith(".jpeg"))return "image/jpeg";if(v.endsWith(".svg"))return "image/svg+xml";
        if(v.endsWith(".woff2"))return "font/woff2";if(v.endsWith(".woff"))return "font/woff";
        if(v.endsWith(".mp4"))return "video/mp4";if(v.endsWith(".webm"))return "video/webm";
        return "application/octet-stream";
    }
    private static WebResourceResponse error(int code,String reason){return new WebResourceResponse("text/plain","UTF-8",code,reason,Collections.singletonMap("Cache-Control","no-store"),new ByteArrayInputStream(reason.getBytes(StandardCharsets.UTF_8)));}
    private WebResourceResponse resource(Uri u,String range){
        if(!local(u))return error(403,"Offline application");
        String p=u.getPath().substring("/assets/".length());
        if(p.contains("\\")||p.indexOf(0)>=0)return error(400,"Invalid path");
        for(String s:p.split("/",-1))if(s.isEmpty()||s.equals(".")||s.equals(".."))return error(400,"Invalid path");
        try{
            String m=mime(p);
            if(m.startsWith("video/")&&range!=null){
                AssetFileDescriptor fd=getAssets().openFd("web/"+p);long total=fd.getLength();
                ByteRange slice;
                try{slice=ByteRange.parse(range,total);}
                catch(IllegalArgumentException e){fd.close();Map<String,String> headers=new LinkedHashMap<>();headers.put("Accept-Ranges","bytes");headers.put("Content-Range","bytes */"+total);
                    return new WebResourceResponse("text/plain","UTF-8",416,"Range Not Satisfiable",headers,new ByteArrayInputStream(new byte[0]));}
                InputStream stream=fd.createInputStream();
                try{ByteRange.skipFully(stream,slice.start);}catch(Exception e){stream.close();throw e;}
                Map<String,String> headers=new LinkedHashMap<>();headers.put("Accept-Ranges","bytes");headers.put("Content-Range",slice.contentRange());headers.put("Content-Length",String.valueOf(slice.length()));headers.put("Cache-Control","no-store");
                return new WebResourceResponse(m,null,206,"Partial Content",headers,ByteRange.limited(stream,slice.length()));
            }
            InputStream in=getAssets().open("web/"+p);
            String enc=m.startsWith("text/")||m.equals("application/json")||m.equals("application/javascript")?"UTF-8":null;
            return new WebResourceResponse(m,enc,200,"OK",Collections.singletonMap("Cache-Control","no-store"),in);
        }catch(Exception e){return error(404,"Not found");}
    }
    @Override public void onCreate(Bundle state){
        super.onCreate(state);openCinema=getIntent().getBooleanExtra("open_cinema",false);view=new WebView(this);WebSettings s=view.getSettings();
        s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setAllowFileAccess(false);s.setAllowContentAccess(true);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);s.setMediaPlaybackRequiresUserGesture(true);
        s.setSupportMultipleWindows(false);s.setJavaScriptCanOpenWindowsAutomatically(false);s.setBuiltInZoomControls(false);s.setDisplayZoomControls(false);
        s.setAllowFileAccessFromFileURLs(false);s.setAllowUniversalAccessFromFileURLs(false);
        view.setBackgroundColor(0xff0b1118);view.setOverScrollMode(View.OVER_SCROLL_NEVER);view.setFocusable(true);
        files=new FileBridge(this);voice=new VoiceBridge(this);
        view.addJavascriptInterface(files,"AndroidFiles");view.addJavascriptInterface(voice,"AndroidVoice");view.addJavascriptInterface(new HostBridge(),"AndroidHost");
        view.setWebChromeClient(new WebChromeClient(){
            @Override public void onPermissionRequest(PermissionRequest request){
                runOnUiThread(()->{
                    boolean audio=false,other=false;
                    for(String r:request.getResources())if(PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(r))audio=true;else other=true;
                    if(!foreground()||!origin(request.getOrigin())||!audio||other){request.deny();return;}
                    if(checkSelfPermission(Manifest.permission.RECORD_AUDIO)==PackageManager.PERMISSION_GRANTED){request.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});return;}
                    if(mic!=null){request.deny();return;}mic=request;requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO},MIC_CODE);
                });
            }
            @Override public void onPermissionRequestCanceled(PermissionRequest request){runOnUiThread(()->{if(mic==request)mic=null;});}
            @Override public boolean onShowFileChooser(WebView w,ValueCallback<Uri[]> cb,FileChooserParams params){
                if(chooser!=null)chooser.onReceiveValue(null);chooser=cb;
                try{
                    Intent open=new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE);
                    String type="*/*";for(String a:params.getAcceptTypes())if(a.contains("/")&&!a.contains(","))type=a;
                    open.setType(type);open.putExtra(Intent.EXTRA_ALLOW_MULTIPLE,false);startActivityForResult(open,OPEN_CODE);return true;
                }catch(RuntimeException e){chooser=null;cb.onReceiveValue(null);notice("No file picker is available.");return true;}
            }
            @Override public void onShowCustomView(View custom,CustomViewCallback cb){
                if(videoView!=null){cb.onCustomViewHidden();return;}
                videoView=custom;videoCallback=cb;setContentView(custom);applyWindow();
            }
            @Override public void onHideCustomView(){hideVideo();}
        });
        view.setWebViewClient(new WebViewClient(){
            @Override public void onPageFinished(WebView v,String url){
                if(START.equals(url)){
                    // Evaluate actual in-process DOM and script readiness, not a
                    // hardcoded success flag. Log a boolean only (no user data).
                    v.evaluateJavascript("(function(){var e=document.getElementById('more');return document.readyState==='complete'&&!!e&&e.getAttribute('aria-label')==='Settings and sources'&&typeof window.libOpen==='function';})()",
                        ready->Log.i(OFFLINE_LOG,"index_dom_ready="+ready));
                    v.evaluateJavascript("(function(){var e=document.getElementById('sky');return e&&e.dataset.bimNativeRenderer==='canvas-fallback'?'canvas-fallback':e&&e.dataset.bimNativeRenderer==='webgl2'?'webgl2':'unknown';})()",
                        renderer->Log.i(OFFLINE_LOG,"index_native_renderer="+renderer));
                }
                if(openCinema&&url!=null&&url.startsWith(START)){openCinema=false;v.evaluateJavascript("window.libOpen&&window.libOpen('cine')",null);}
            }
            @Override public void onReceivedError(WebView v,WebResourceRequest r,WebResourceError e){
                if(r.isForMainFrame())Log.w(OFFLINE_LOG,"main_resource_error="+e.getErrorCode()+",local="+local(r.getUrl()));
            }
            @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){
                if(!"GET".equals(r.getMethod()))return error(405,"Method not allowed");
                String range=null;for(Map.Entry<String,String> h:r.getRequestHeaders().entrySet())if("Range".equalsIgnoreCase(h.getKey()))range=h.getValue();
                WebResourceResponse response=resource(r.getUrl(),range);
                if(r.isForMainFrame())Log.i(OFFLINE_LOG,"main_intercept_status="+response.getStatusCode()+",local="+local(r.getUrl()));
                return response;
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){
                Uri u=r.getUrl();
                if(local(u))return false;
                if(r.isForMainFrame()&&r.hasGesture()&&"https".equals(u.getScheme())){
                    try{startActivity(new Intent(Intent.ACTION_VIEW,u));}catch(ActivityNotFoundException e){notice("No browser available");}
                }return true;
            }
        });
        view.setDownloadListener((url,ua,content,mime,len)->notice("Use the in-app Download or Share button."));
        setContentView(view);Log.i(OFFLINE_LOG,"navigate_local_index,block_network="+s.getBlockNetworkLoads());view.loadUrl(START);applyWindow();
    }
    private void hideVideo(){
        if(videoView==null)return;videoView=null;setContentView(view);
        WebChromeClient.CustomViewCallback cb=videoCallback;videoCallback=null;if(cb!=null)cb.onCustomViewHidden();applyWindow();
    }
    private void applyWindow(){
        boolean immersive=foreground&&(cinema||videoView!=null);
        getWindow().getDecorView().setSystemUiVisibility(immersive?(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY|View.SYSTEM_UI_FLAG_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_STABLE|View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION):0);
        if(foreground&&(keepScreen||videoView!=null))getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }
    public final class HostBridge {
        @JavascriptInterface public boolean preferLowPowerRenderer(){
            // Android emulator virtual GPUs can expose WebGL as supported even
            // when shaders run entirely in software. Select the existing
            // bounded Canvas renderer before context creation on these devices.
            String hw=android.os.Build.HARDWARE;
            return "ranchu".equalsIgnoreCase(hw)||"goldfish".equalsIgnoreCase(hw);
        }
        @JavascriptInterface public void screen(boolean full,boolean awake){runOnUiThread(()->{cinema=full;keepScreen=awake;applyWindow();});}
    }
    @Override public void onWindowFocusChanged(boolean focused){super.onWindowFocusChanged(focused);if(focused)applyWindow();}
    @Override public void onRequestPermissionsResult(int code,String[] permissions,int[] results){
        super.onRequestPermissionsResult(code,permissions,results);
        if(code==MIC_CODE&&mic!=null){
            PermissionRequest r=mic;mic=null;
            if(results.length>0&&results[0]==PackageManager.PERMISSION_GRANTED)r.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE});else r.deny();
        }
    }
    @Override protected void onActivityResult(int request,int result,Intent data){
        super.onActivityResult(request,result,data);
        if(request==FileBridge.EXPORT_CODE){files.documentResult(result,data);return;}
        if(request==OPEN_CODE&&chooser!=null){
            ValueCallback<Uri[]> cb=chooser;chooser=null;Uri u=result==RESULT_OK&&data!=null?data.getData():null;
            if(u!=null&&"content".equals(u.getScheme()))cb.onReceiveValue(new Uri[]{u});else cb.onReceiveValue(null);
        }
    }
    @Override protected void onPause(){
        Log.i(OFFLINE_LOG,"lifecycle_main_pause_begin");foreground=false;super.onPause();
        if(view!=null){
            view.evaluateJavascript("window.BIMNativePause&&window.BIMNativePause()",null);
            Log.i(OFFLINE_LOG,"lifecycle_main_pause_js_queued");
            view.onPause();Log.i(OFFLINE_LOG,"lifecycle_main_view_paused");
            view.pauseTimers();Log.i(OFFLINE_LOG,"lifecycle_main_timers_paused");
        }
        if(voice!=null)voice.stop();Log.i(OFFLINE_LOG,"lifecycle_main_voice_stopped");
        applyWindow();Log.i(OFFLINE_LOG,"lifecycle_main_pause_end");
    }
    @Override protected void onResume(){
        Log.i(OFFLINE_LOG,"lifecycle_main_resume_begin");super.onResume();foreground=true;
        if(view!=null){view.onResume();Log.i(OFFLINE_LOG,"lifecycle_main_view_resumed");view.resumeTimers();Log.i(OFFLINE_LOG,"lifecycle_main_timers_resumed");js("window.BIMNativeSpeechRefresh&&window.BIMNativeSpeechRefresh()");}
        applyWindow();Log.i(OFFLINE_LOG,"lifecycle_main_resume_end");
    }
    @Override public void onBackPressed(){
        Log.i(OFFLINE_LOG,"lifecycle_main_back");
        if(videoView!=null){hideVideo();return;}
        if(view==null){super.onBackPressed();return;}
        view.evaluateJavascript("Boolean(window.BIMNativeBack&&window.BIMNativeBack())",s->{Log.i(OFFLINE_LOG,"lifecycle_main_back_js="+s);if(!"true".equals(s)&&!isFinishing())finish();});
    }
    @Override protected void onDestroy(){
        Log.i(OFFLINE_LOG,"lifecycle_main_destroy_begin");
        exiting=true;if(mic!=null){mic.deny();mic=null;}if(chooser!=null){chooser.onReceiveValue(null);chooser=null;}
        if(voice!=null)voice.destroy();if(files!=null)files.abort();Log.i(OFFLINE_LOG,"lifecycle_main_bridges_destroyed");
        if(view!=null){view.removeJavascriptInterface("AndroidVoice");view.removeJavascriptInterface("AndroidFiles");view.removeJavascriptInterface("AndroidHost");view.stopLoading();Log.i(OFFLINE_LOG,"lifecycle_main_loading_stopped");view.destroy();view=null;Log.i(OFFLINE_LOG,"lifecycle_main_view_destroyed");}
        super.onDestroy();Log.i(OFFLINE_LOG,"lifecycle_main_destroy_end");
    }
}
