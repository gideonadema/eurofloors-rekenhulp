package nl.eurofloors.rekenhulp;

import android.app.Activity;
import android.content.ContentValues;
import android.content.Context;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.provider.MediaStore;
import android.util.Base64;
import android.view.View;
import android.view.Window;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;
import java.util.concurrent.ConcurrentHashMap;

public class Main extends Activity {
    static final String BASE = "https://eurofloors.local/";
    static final int REQ_FILE = 11;
    WebView web;
    ValueCallback<Uri[]> fileCb;
    Uri cameraUri;
    final ConcurrentHashMap<String, String> results = new ConcurrentHashMap<String, String>();

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        Window w = getWindow();
        w.setStatusBarColor(Color.parseColor("#0B0B0B"));
        w.setNavigationBarColor(Color.parseColor("#0B0B0B"));
        web = new WebView(this);
        web.setBackgroundColor(Color.parseColor("#0B0B0B"));
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setUserAgentString(s.getUserAgentString() + " eurofloorsApp/1.0");
        web.addJavascriptInterface(new Bridge(), "Native");
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView v, String url) {
                if (url.startsWith(BASE)) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); } catch (Exception e) { }
                return true;
            }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
                if (fileCb != null) fileCb.onReceiveValue(null);
                fileCb = cb;
                cameraUri = null;
                Intent i;
                try {
                    boolean video = false;
                    for (String t : p.getAcceptTypes()) if (t != null && t.startsWith("video")) video = true;
                    if (p.isCaptureEnabled() && Build.VERSION.SDK_INT >= 29) {
                        cameraUri = video ? newVideoUri("vloer") : newImageUri("vloer");
                        i = new Intent(video ? MediaStore.ACTION_VIDEO_CAPTURE : MediaStore.ACTION_IMAGE_CAPTURE);
                        i.putExtra(MediaStore.EXTRA_OUTPUT, cameraUri);
                        i.addFlags(Intent.FLAG_GRANT_WRITE_URI_PERMISSION);
                    } else {
                        i = p.createIntent();
                        if (p.getMode() == FileChooserParams.MODE_OPEN_MULTIPLE)
                            i.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true);
                    }
                    startActivityForResult(i, REQ_FILE);
                } catch (Exception e) {
                    fileCb = null;
                    return false;
                }
                return true;
            }
        });
        String html;
        try { html = new String(read(getAssets().open("index.html")), "UTF-8"); }
        catch (Exception e) { html = "<p>Kon de app niet laden.</p>"; }
        web.loadDataWithBaseURL(BASE, html, "text/html", "UTF-8", null);
        setContentView(web);
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        if (req != REQ_FILE || fileCb == null) { super.onActivityResult(req, res, data); return; }
        Uri[] out = null;
        if (res == RESULT_OK) {
            if (cameraUri != null) out = new Uri[]{cameraUri};
            else if (data != null && data.getClipData() != null) {
                int n = data.getClipData().getItemCount();
                out = new Uri[n];
                for (int k = 0; k < n; k++) out[k] = data.getClipData().getItemAt(k).getUri();
            } else if (data != null && data.getData() != null) out = new Uri[]{data.getData()};
        } else if (cameraUri != null) {
            try { getContentResolver().delete(cameraUri, null, null); } catch (Exception e) { }
        }
        fileCb.onReceiveValue(out);
        fileCb = null;
        cameraUri = null;
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("window.appBack?appBack():false", new ValueCallback<String>() {
            public void onReceiveValue(String v) { if (!"true".equals(v)) Main.super.onBackPressed(); }
        });
    }

    Uri newVideoUri(String prefix) {
        ContentValues cv = new ContentValues();
        String name = prefix + "-" + new SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(new Date()) + ".mp4";
        cv.put(MediaStore.Video.Media.DISPLAY_NAME, name);
        cv.put(MediaStore.Video.Media.MIME_TYPE, "video/mp4");
        cv.put(MediaStore.Video.Media.RELATIVE_PATH, Environment.DIRECTORY_MOVIES + "/eurofloors");
        return getContentResolver().insert(MediaStore.Video.Media.EXTERNAL_CONTENT_URI, cv);
    }

    Uri newImageUri(String prefix) {
        ContentValues cv = new ContentValues();
        String name = prefix + "-" + new SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(new Date()) + ".jpg";
        cv.put(MediaStore.Images.Media.DISPLAY_NAME, name);
        cv.put(MediaStore.Images.Media.MIME_TYPE, "image/jpeg");
        cv.put(MediaStore.Images.Media.RELATIVE_PATH, Environment.DIRECTORY_PICTURES + "/eurofloors");
        return getContentResolver().insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, cv);
    }

    Uri saveJpeg(String b64) throws Exception {
        if (Build.VERSION.SDK_INT < 29) throw new Exception("Android 10 of nieuwer nodig");
        byte[] bytes = Base64.decode(b64, Base64.DEFAULT);
        Uri u = newImageUri("voor-na");
        OutputStream os = getContentResolver().openOutputStream(u);
        os.write(bytes);
        os.close();
        return u;
    }

    void js(final String code) {
        web.post(new Runnable() { public void run() { web.evaluateJavascript(code, null); } });
    }

    static byte[] read(InputStream in) throws Exception {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] buf = new byte[16384];
        int n;
        while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
        in.close();
        return out.toByteArray();
    }

    class Bridge {
        @JavascriptInterface
        public void get(final String id, final String url) {
            if (!id.matches("[a-z0-9]+")) return;
            new Thread(new Runnable() {
                public void run() {
                    int status = 0;
                    String body = "";
                    try {
                        if (!url.startsWith("https://api.pdok.nl/")) throw new Exception("niet toegestaan");
                        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
                        c.setConnectTimeout(15000);
                        c.setReadTimeout(30000);
                        c.setRequestProperty("Accept", "application/json");
                        c.setRequestProperty("User-Agent", "eurofloors-rekenhulp/1.0");
                        status = c.getResponseCode();
                        body = new String(read(status < 400 ? c.getInputStream() : c.getErrorStream()), "UTF-8");
                    } catch (Exception e) {
                        body = String.valueOf(e.getMessage());
                    }
                    results.put(id, body);
                    js("window." + id + "&&window." + id + "(" + status + ")");
                }
            }).start();
        }

        @JavascriptInterface
        public String take(String id) {
            String r = results.remove(id);
            return r == null ? "" : r;
        }

        @JavascriptInterface
        public void saveImage(String b64) {
            try { saveJpeg(b64); js("toast('Opgeslagen in Foto\\'s')"); }
            catch (Exception e) { toastNative("Opslaan lukte niet: " + e.getMessage()); }
        }

        @JavascriptInterface
        public void shareImage(String b64, String text) {
            try {
                Uri u = saveJpeg(b64);
                Intent i = new Intent(Intent.ACTION_SEND);
                i.setType("image/jpeg");
                i.putExtra(Intent.EXTRA_STREAM, u);
                i.putExtra(Intent.EXTRA_TEXT, text);
                i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                startActivity(Intent.createChooser(i, "Deel voor/na"));
            } catch (Exception e) { toastNative("Delen lukte niet: " + e.getMessage()); }
        }

        @JavascriptInterface
        public void print() {
            web.post(new Runnable() {
                public void run() {
                    PrintManager pm = (PrintManager) getSystemService(Context.PRINT_SERVICE);
                    String name = "eurofloors-materiaallijst";
                    pm.print(name, web.createPrintDocumentAdapter(name),
                        new PrintAttributes.Builder().setMediaSize(PrintAttributes.MediaSize.ISO_A4).build());
                }
            });
        }
    }

    void toastNative(final String msg) {
        runOnUiThread(new Runnable() { public void run() { Toast.makeText(Main.this, msg, Toast.LENGTH_LONG).show(); } });
    }
}
