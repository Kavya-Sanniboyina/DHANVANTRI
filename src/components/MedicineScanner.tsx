import { useState, useRef, useEffect } from 'react';
import { Camera, Upload, AlertTriangle, CheckCircle, Leaf, X, Loader2, Sparkles } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { scanMedicine, submitMedicineFeedback, type MedicineScanResponse } from '@/services/backendApi';

interface ScanResult {
  response: MedicineScanResponse;
}

// Utility to convert canvas blob to File
const blobToFile = (blob: Blob, fileName: string): File => {
  return new File([blob], fileName, { type: 'image/jpeg' });
};

const TrainingFeedback = ({ scanId, predictedName }: { scanId?: string; predictedName: string }) => {
  const [isSubmitted, setIsSubmitted] = useState(false);
  const [isCorrect, setIsCorrect] = useState<boolean | null>(null);
  const [correctName, setCorrectName] = useState(predictedName);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async () => {
    if (!scanId) return;
    setIsSubmitting(true);
    try {
      await submitMedicineFeedback(scanId, isCorrect ? predictedName : correctName);
      setIsSubmitted(true);
    } catch (e) {
      console.error(e);
    } finally {
      setIsSubmitting(false);
    }
  };

  if (isSubmitted) {
    return (
      <motion.div
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        className="glass-card p-6 rounded-3xl bg-green-500/10 border-green-500/20 flex items-center gap-4"
      >
        <div className="w-12 h-12 rounded-full bg-green-500/20 flex items-center justify-center text-green-500">
          <CheckCircle size={24} />
        </div>
        <div>
          <h4 className="font-display text-lg text-foreground">Thank you for the training data!</h4>
          <p className="text-sm text-muted-foreground">This scan will be used to improve future accuracy.</p>
        </div>
      </motion.div>
    );
  }

  return (
    <div className="glass-card p-6 rounded-3xl border border-dashed border-border/60 bg-secondary/5">
      <div className="flex items-center gap-3 mb-4">
        <Sparkles className="text-sacred-gold" size={20} />
        <h4 className="font-medium text-foreground">Help us improve the scanner</h4>
      </div>

      {isCorrect === null ? (
        <div className="space-y-4">
          <p className="text-sm text-muted-foreground">Was the prediction <span className="text-foreground font-bold">{predictedName}</span> correct?</p>
          <div className="flex gap-3">
            <button
              onClick={() => setIsCorrect(true)}
              className="flex-1 py-2 px-4 bg-green-500/10 text-green-600 rounded-xl hover:bg-green-500/20 transition-colors font-medium text-sm"
            >
              Yes, Perfect
            </button>
            <button
              onClick={() => setIsCorrect(false)}
              className="flex-1 py-2 px-4 bg-destructive/10 text-destructive rounded-xl hover:bg-destructive/20 transition-colors font-medium text-sm"
            >
              No, It's different
            </button>
          </div>
        </div>
      ) : (
        <div className="space-y-4">
          {!isCorrect && (
            <div>
              <label className="text-xs text-muted-foreground uppercase font-bold mb-1 block">Specify Correct Name</label>
              <input
                type="text"
                value={correctName}
                onChange={(e) => setCorrectName(e.target.value)}
                placeholder="Enter medicine name..."
                className="w-full bg-background border border-border rounded-xl px-4 py-2 focus:ring-2 focus:ring-primary/20 outline-none"
              />
            </div>
          )}
          <div className="flex gap-3">
            <button
              onClick={() => setIsCorrect(null)}
              className="py-2 px-4 border border-border rounded-xl text-muted-foreground hover:bg-secondary/50 transition-colors text-sm"
            >
              Back
            </button>
            <button
              onClick={handleSubmit}
              disabled={isSubmitting || (!isCorrect && !correctName)}
              className="flex-1 py-2 px-4 bg-primary text-primary-foreground rounded-xl shadow-lg hover:shadow-primary/20 transition-all font-bold text-sm flex items-center justify-center gap-2"
            >
              {isSubmitting ? <Loader2 size={16} className="animate-spin" /> : <CheckCircle size={16} />}
              Confirm & Train
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

const MedicineScanner = () => {
  const [activeTab, setActiveTab] = useState<'camera' | 'upload'>('camera');
  const [scanResult, setScanResult] = useState<ScanResult | null>(null);
  const [isScanning, setIsScanning] = useState(false);
  const [cameraError, setCameraError] = useState<string | null>(null);
  const [isCheckingCamera, setIsCheckingCamera] = useState(false);
  const [isCameraReady, setIsCameraReady] = useState(false);
  const [lastCapturedImage, setLastCapturedImage] = useState<string | null>(null);
  const videoRef = useRef<HTMLVideoElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const streamRef = useRef<MediaStream | null>(null);

  // Initialize camera
  useEffect(() => {
    if (activeTab === 'camera') {
      startCamera();
    }
    return () => {
      stopCamera();
    };
  }, [activeTab]);

  const startCamera = async (forceBasic = false) => {
    try {
      setCameraError(null);
      setIsCameraReady(false);
      setIsCheckingCamera(true);
      console.log('--- Resilient Camera Init ---');

      const constraintOptions: MediaStreamConstraints[] = forceBasic
        ? [{ video: true }]
        : [
          { video: { facingMode: { ideal: 'environment' }, width: { ideal: 1280 }, height: { ideal: 720 } } },
          { video: { facingMode: 'environment' } },
          { video: true }
        ];

      let stream: MediaStream | null = null;
      let lastErr: any = null;

      for (const constraints of constraintOptions) {
        try {
          console.log('Trying constraints:', JSON.stringify(constraints));
          stream = await navigator.mediaDevices.getUserMedia(constraints);
          if (stream) break;
        } catch (e) {
          lastErr = e;
        }
      }

      if (!stream) {
        throw lastErr || new Error("No camera device found.");
      }

      if (streamRef.current) {
        streamRef.current.getTracks().forEach(track => track.stop());
      }

      streamRef.current = stream;

      // Wait for ref to be ready if it's not
      if (!videoRef.current) {
        console.warn('Video ref null, waiting for mount...');
        await new Promise(resolve => setTimeout(resolve, 500));
      }

      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        try {
          await videoRef.current.play();
          setIsCameraReady(true);
          console.log('✓ Video playing');
        } catch (e) {
          console.error('Play error (muted fallback?):', e);
          setIsCameraReady(true); // Force ready so they can try to capture
        }
      } else {
        throw new Error("Video element not found in DOM");
      }
    } catch (error) {
      console.error('Fatal Camera Error:', error);
      const msg = error instanceof Error ? error.message : "Access Denied";
      setCameraError(`Camera Error: ${msg}. Try refreshing or clicking below.`);
    } finally {
      setIsCheckingCamera(false);
    }
  };

  const stopCamera = () => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach(track => track.stop());
      streamRef.current = null;
    }
  };

  // Capture photo and process
  const captureAndScan = async () => {
    if (!videoRef.current || !canvasRef.current || !isCameraReady) return;

    try {
      const video = videoRef.current;
      const canvas = canvasRef.current;
      const context = canvas.getContext('2d');
      if (!context) return;

      // Ensure video has actual dimensions
      if (video.videoWidth === 0 || video.videoHeight === 0) {
        throw new Error("Camera frame is not ready. Please wait.");
      }

      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      context.drawImage(video, 0, 0);

      // Show immediate preview
      const previewData = canvas.toDataURL('image/jpeg', 0.8);
      setLastCapturedImage(previewData);

      // Convert to Blob and send
      canvas.toBlob(async (blob) => {
        if (blob) {
          const file = blobToFile(blob, 'medicine-capture.jpg');
          await processMedicineImage(file);
        }
      }, 'image/jpeg', 0.9);

    } catch (error) {
      console.error('Capture error:', error);
      setScanResult({
        response: {
          medicine_name: null,
          confidence: 0,
          error: error instanceof Error ? error.message : 'Capture failed',
        },
      });
    }
  };

  // Process image via backend API
  const processMedicineImage = async (file: File) => {
    try {
      setIsScanning(true);
      setScanResult(null); // Clear previous results
      const response = await scanMedicine(file);
      setScanResult({
        response,
      });
      if (response.error) {
        console.warn('Medicine scanner warning:', response.error);
      }
    } catch (error) {
      console.error('Medicine scan error:', error);
      const errorMsg = error instanceof Error ? error.message : 'Could not reach analysis server';
      setScanResult({
        response: {
          medicine_name: null,
          confidence: 0,
          error: `${errorMsg}. Please ensure the backend server is running and Tesseract OCR is installed.`,
        },
      });
    } finally {
      setIsScanning(false);
    }
  };

  // Handle file upload
  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    setIsScanning(true);
    await processMedicineImage(file);
  };

  const clearResult = () => {
    setScanResult(null);
    setLastCapturedImage(null);
  };

  return (
    <div className="w-full space-y-8 flex-1 min-h-0 overflow-y-auto pb-8">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="font-display text-3xl text-foreground">Medicine Scanner</h1>
          <p className="text-muted-foreground">Identify medicines and find Ayurvedic alternatives</p>
        </div>
        <div className="glass-card p-1 rounded-xl flex gap-1">
          <button
            onClick={() => setActiveTab('camera')}
            className={`px-5 py-2.5 rounded-lg text-sm font-medium transition-all flex items-center gap-2 ${activeTab === 'camera'
              ? 'bg-primary text-primary-foreground shadow-sm'
              : 'text-muted-foreground hover:bg-secondary/50'
              }`}
          >
            <Camera size={18} />
            <span className="hidden sm:inline">Camera</span>
          </button>
          <button
            onClick={() => setActiveTab('upload')}
            className={`px-5 py-2.5 rounded-lg text-sm font-medium transition-all flex items-center gap-2 ${activeTab === 'upload'
              ? 'bg-primary text-primary-foreground shadow-sm'
              : 'text-muted-foreground hover:bg-secondary/50'
              }`}
          >
            <Upload size={18} />
            <span className="hidden sm:inline">Upload</span>
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-12 gap-8 items-start h-full">
        {/* Input Section - Left Column */}
        <motion.div
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          className="xl:col-span-5 glass-card p-6 rounded-3xl border border-border/50 relative overflow-hidden min-h-[500px] flex flex-col"
        >
          <div className="flex-1 flex flex-col bg-black/5 rounded-2xl overflow-hidden relative border border-border/10">
            <AnimatePresence mode="wait">
              {activeTab === 'camera' ? (
                <motion.div
                  key="camera"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="h-full flex flex-col"
                >
                  <div className="relative aspect-square md:aspect-video rounded-3xl overflow-hidden bg-black/40 border border-white/10 shadow-inner">
                    <video
                      ref={videoRef}
                      autoPlay
                      playsInline
                      muted
                      className={`w-full h-full object-cover absolute inset-0 transition-opacity duration-500 ${(cameraError || isCheckingCamera || !isCameraReady) ? 'opacity-0' : 'opacity-100'}`}
                    />

                    {cameraError ? (
                      <div className="absolute inset-0 z-20 flex flex-col items-center justify-center h-full text-center p-6 bg-black/80">
                        <AlertTriangle size={48} className="mb-4 text-destructive opacity-80" />
                        <p className="max-w-xs text-sm text-foreground mb-4 font-medium">{cameraError}</p>
                        <button
                          onClick={() => startCamera()}
                          className="px-6 py-3 bg-primary text-primary-foreground rounded-xl mb-3 font-bold shadow-lg hover:scale-105 transition-transform"
                        >
                          Retry High Quality
                        </button>
                        <button
                          onClick={() => startCamera(true)}
                          className="text-xs text-primary underline font-medium hover:text-primary/80"
                        >
                          Try Standard Mode
                        </button>
                      </div>
                    ) : isCheckingCamera ? (
                      <div className="absolute inset-0 z-20 flex flex-col items-center justify-center h-full text-center p-6 bg-black/40 backdrop-blur-sm">
                        <Loader2 size={48} className="mb-4 text-primary animate-spin" />
                        <p className="max-w-xs text-sm text-muted-foreground animate-pulse mb-6 font-medium">Initializing Camera Hardware...</p>
                        <button
                          onClick={() => startCamera(true)}
                          className="px-4 py-2 border border-primary/30 text-primary rounded-lg text-xs font-bold hover:bg-primary/20 transition-colors"
                        >
                          Skip Hardware Check
                        </button>
                      </div>
                    ) : null}

                    {/* Standard UI Overlays */}
                    {!cameraError && !isCheckingCamera && (
                      <>
                        {lastCapturedImage && isScanning && (
                          <img
                            src={lastCapturedImage}
                            className="w-full h-full object-cover absolute inset-0 z-10 brightness-50 grayscale animate-pulse"
                            alt="Captured"
                          />
                        )}

                        <div className="absolute inset-0 border-[2px] border-dashed border-white/20 m-8 rounded-2xl pointer-events-none z-10" />

                        <div className="absolute inset-x-0 top-1/2 -translate-y-1/2 flex justify-center z-10">
                          <div className="relative w-48 h-12">
                            <div className="absolute inset-0 border-l-4 border-t-4 border-primary w-8 h-8 rounded-tl-xl" />
                            <div className="absolute inset-0 border-r-4 border-t-4 border-primary w-8 h-8 rounded-tr-xl right-0" />
                            <div className="absolute inset-0 border-l-4 border-b-4 border-primary w-8 h-8 rounded-bl-xl bottom-0" />
                            <div className="absolute inset-0 border-r-4 border-b-4 border-primary w-8 h-8 rounded-br-xl right-0 bottom-0" />
                            <div className="absolute inset-0 flex items-center justify-center">
                              <span className="text-white text-[10px] uppercase tracking-widest font-bold bg-black/40 px-3 py-1 rounded-full backdrop-blur-md">
                                Align medicine text here
                              </span>
                            </div>
                          </div>
                        </div>

                        {isScanning && (
                          <div className="absolute inset-0 bg-primary/10 z-10 animate-pulse pointer-events-none">
                            <div className="absolute inset-0 flex items-center justify-center">
                              <div className="w-16 h-16 border-4 border-primary border-t-transparent rounded-full animate-spin" />
                            </div>
                          </div>
                        )}
                      </>
                    )}
                  </div>

                  {/* Action Bar */}
                  <div className="mt-6 p-2 space-y-4">
                    <div className="flex items-center gap-3 p-3 bg-secondary/30 rounded-xl border border-border/50">
                      <AlertTriangle size={16} className="text-sacred-gold shrink-0" />
                      <p className="text-[11px] text-muted-foreground leading-tight">
                        For best results, place medicine on a flat surface in good lighting and hold your phone steady.
                      </p>
                    </div>
                    <button
                      onClick={captureAndScan}
                      disabled={isScanning}
                      className={`btn-sacred w-full py-5 text-lg font-bold shadow-xl relative overflow-hidden group ${isScanning ? 'opacity-70' : ''}`}
                    >
                      {isScanning ? (
                        <div className="flex items-center gap-2 justify-center">
                          <Loader2 className="animate-spin" />
                          <span className="animate-pulse">Analyzing Medicine...</span>
                        </div>
                      ) : (
                        <div className="flex items-center gap-2 justify-center">
                          <Camera size={22} className="group-hover:scale-110 transition-transform" />
                          {(!isCameraReady && !cameraError) ? 'Connecting Camera...' : 'Capture & Identify'}
                        </div>
                      )}
                    </button>
                  </div>
                  <canvas ref={canvasRef} style={{ display: 'none' }} />
                </motion.div>
              ) : (
                <motion.div
                  key="upload"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="h-full flex flex-col items-center justify-center p-8 bg-secondary/5"
                >
                  <div
                    className="w-full h-full border-2 border-dashed border-border hover:border-primary/50 rounded-2xl flex flex-col items-center justify-center cursor-pointer transition-all hover:bg-background/50 group"
                    onClick={() => fileInputRef.current?.click()}
                  >
                    <div className="w-20 h-20 rounded-full bg-secondary/30 flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                      <Upload size={32} className="text-muted-foreground group-hover:text-primary transition-colors" />
                    </div>
                    <p className="font-display text-lg mb-2">Click or Drag Image</p>
                    <p className="text-sm text-muted-foreground">Supported formats: JPG, PNG</p>
                  </div>
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept="image/*"
                    onChange={handleFileUpload}
                    style={{ display: 'none' }}
                  />
                  {isScanning && (
                    <div className="mt-6 w-full py-4 bg-background/80 backdrop-blur rounded-xl flex items-center justify-center gap-3 font-medium text-foreground border border-primary/20">
                      <Loader2 className="animate-spin text-primary" /> Processing upload...
                    </div>
                  )}
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </motion.div>

        {/* Results Section - Right Column */}
        <div className="xl:col-span-7 h-full">
          <AnimatePresence mode="wait">
            {!scanResult ? (
              <motion.div
                key="empty"
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, y: -10 }}
                className="glass-card p-12 rounded-3xl flex flex-col items-center justify-center text-center h-full min-h-[500px] border border-dashed border-border/60 bg-secondary/5"
              >
                <div className="w-32 h-32 rounded-full bg-gradient-to-br from-primary/10 to-sacred-gold/10 flex items-center justify-center mb-8 animate-pulse-slow">
                  <Sparkles className="w-12 h-12 text-primary/50" />
                </div>
                <h3 className="font-display text-3xl text-foreground mb-4">Start Your Analysis</h3>
                <p className="text-lg text-muted-foreground max-w-md leading-relaxed">
                  Point your camera at any medicine strip, bottle, or prescription to instantly identify it and discover safe Ayurvedic alternatives.
                </p>
              </motion.div>
            ) : (
              <motion.div
                key="results"
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                className="space-y-6"
              >
                {scanResult.response.error && (
                  <div className="p-4 bg-destructive/10 border border-destructive/20 rounded-2xl flex items-center gap-3 text-destructive">
                    <AlertTriangle className="shrink-0" size={20} />
                    <p className="text-sm font-medium">{scanResult.response.error}</p>
                  </div>
                )}

                {/* Main Result Card */}
                <div className="glass-card p-8 rounded-3xl border-l-[6px] border-primary relative overflow-hidden group hover:shadow-lg transition-shadow">
                  <div className="absolute top-0 right-0 p-6 opacity-10 group-hover:opacity-20 transition-opacity">
                    <Leaf className="w-32 h-32 text-primary rotate-12" />
                  </div>

                  <div className="relative z-10">
                    <div className="flex items-start justify-between mb-6">
                      <div>
                        <span className="text-xs font-bold uppercase tracking-widest text-primary mb-2 block">Detected Medicine</span>
                        <h2 className="font-display text-4xl text-foreground flex items-center gap-3">
                          {scanResult.response.medicine_name || 'Unknown'}
                          {scanResult.response.confidence > 0.7 && <CheckCircle className="w-8 h-8 text-green-500" />}
                        </h2>
                        <p className="text-lg text-muted-foreground mt-1">{scanResult.response.category || 'Category Unidentified'}</p>
                      </div>
                      <div className={`flex flex-col items-center justify-center w-16 h-16 rounded-2xl ${scanResult.response.confidence > 0.8 ? 'bg-green-500/10 text-green-500' : 'bg-yellow-500/10 text-yellow-500'}`}>
                        <span className="text-xl font-bold">{Math.round((scanResult.response.confidence || 0) * 100)}%</span>
                        <span className="text-[10px] uppercase font-bold">Match</span>
                      </div>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                      <div className="p-4 bg-background/50 rounded-xl border border-border/50">
                        <span className="text-xs text-muted-foreground uppercase tracking-wider font-bold mb-1 block">Primary Usage</span>
                        <p className="font-medium text-foreground">{scanResult.response.uses || 'Information not available'}</p>
                      </div>
                      <div className="p-4 bg-background/50 rounded-xl border border-border/50">
                        <span className="text-xs text-muted-foreground uppercase tracking-wider font-bold mb-1 block">Safety Profile</span>
                        <p className="font-medium text-foreground">Consult physician before use</p>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Alternatives List */}
                <div className="glass-card p-8 rounded-3xl">
                  <h3 className="font-display text-2xl text-foreground mb-6 flex items-center gap-3">
                    <Leaf className="w-6 h-6 text-herbal" />
                    Natural Ayurvedic Alternatives
                  </h3>
                  <div className="space-y-4">
                    {scanResult.response.ayurvedic_remedies && scanResult.response.ayurvedic_remedies.length > 0 ? (
                      scanResult.response.ayurvedic_remedies.map((alt, idx) => (
                        <div key={idx} className="p-6 bg-secondary/20 rounded-2xl border border-border/40 hover:border-primary/30 transition-colors">
                          <div className="flex items-center justify-between mb-3">
                            <h4 className="font-display text-xl text-primary">{alt.name}</h4>
                            <span className="text-[10px] px-2 py-1 bg-primary/10 text-primary rounded-full uppercase font-bold">Ayurvedic</span>
                          </div>
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm mb-4">
                            <div>
                              <span className="text-muted-foreground font-medium">Benefits:</span>
                              <p className="text-foreground">{alt.benefits}</p>
                            </div>
                            <div>
                              <span className="text-muted-foreground font-medium">Usage:</span>
                              <p className="text-foreground">{alt.usage}</p>
                            </div>
                          </div>
                          <div className="p-3 bg-background/40 rounded-lg text-xs border border-border/30">
                            <p><span className="font-bold text-primary italic">Expert Tip:</span> {alt.expert_advice || alt.preparation}</p>
                          </div>
                        </div>
                      ))
                    ) : (
                      <p className="text-muted-foreground italic">No specific Ayurvedic alternatives found for this medicine.</p>
                    )}
                  </div>
                </div>

                {/* Training Feedback Section */}
                <TrainingFeedback
                  scanId={scanResult.response.scan_id}
                  predictedName={scanResult.response.medicine_name || ''}
                />

                <button
                  onClick={clearResult}
                  className="w-full py-4 text-sm text-muted-foreground hover:text-foreground transition-colors border border-dashed border-border rounded-xl"
                >
                  Clear results and scan another
                </button>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </div>
    </div>
  );
};

export default MedicineScanner;
