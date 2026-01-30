import { useState, useRef, useCallback, useEffect } from 'react';
import { analyzeDiagnosis, DiagnosisType, VisualDiagnosisResponse } from '@/services/backendApi';

export interface SkinCondition {
  condition: string;
  severity: 'none' | 'mild' | 'moderate' | 'severe';
  confidence: number;
  causes: string[];
  ayurvedicRemedies: {
    internal: string[];
    external: string[];
    lifestyle: string[];
    herbs: string[];
  };
  warnings: string[];
  acneSpecific?: {
    type: 'comedonal' | 'inflammatory' | 'nodular' | 'cystic';
    doshas: string[];
    dohaBalance: string;
  };
}

interface VisualAnalysisResult {
  conditions: SkinCondition[];
  overallAssessment: string;
  confidence: number;
  recommendations: string[];
  doshaType?: 'Vata' | 'Pitta' | 'Kapha' | 'Mixed';
  backend?: Pick<VisualDiagnosisResponse, 'analysis_type' | 'method'>;
}

interface UseVisualDiagnosisReturn {
  isAnalyzing: boolean;
  isCameraOpen: boolean;
  result: VisualAnalysisResult | null;
  error: string | null;
  diagnosisType: DiagnosisType;
  setDiagnosisType: (t: DiagnosisType) => void;
  setError: (error: string | null) => void;
  videoRef: React.RefObject<HTMLVideoElement>;
  canvasRef: React.RefObject<HTMLCanvasElement>;
  openCamera: () => Promise<void>;
  closeCamera: () => void;
  captureAndAnalyze: () => Promise<void>;
  uploadAndAnalyze: (file: File) => Promise<void>;
  clearResult: () => void;
}

export const useVisualDiagnosis = (): UseVisualDiagnosisReturn => {
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [isCameraOpen, setIsCameraOpen] = useState(false);
  const [result, setResult] = useState<VisualAnalysisResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [diagnosisType, setDiagnosisType] = useState<DiagnosisType>('skin');

  const videoRef = useRef<HTMLVideoElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const streamRef = useRef<MediaStream | null>(null);

  const clearResult = useCallback(() => {
    setResult(null);
    setError(null);
  }, []);

  // Clear results when diagnosis type changes
  useEffect(() => {
    setResult(null);
    setError(null);
  }, [diagnosisType]);

  const openCamera = useCallback(async () => {
    try {
      setError(null);

      // Enhanced camera constraints for medical imaging
      const constraints: MediaStreamConstraints = {
        video: {
          facingMode: 'environment', // Use back camera on mobile
          width: { ideal: 1920, min: 1280 },
          height: { ideal: 1080, min: 720 },
          aspectRatio: { ideal: 16 / 9 },
          // Advanced settings for better medical imaging
          focusMode: 'continuous',
          exposureMode: 'continuous',
          whiteBalanceMode: 'continuous',
          // Request higher quality
          frameRate: { ideal: 30 },
        } as MediaTrackConstraints,
      };

      let stream: MediaStream;

      // Check support for mediaDevices or legacy API
      if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
        stream = await navigator.mediaDevices.getUserMedia(constraints);
        streamRef.current = stream;
      } else {
        // Fallback for older browsers (navigator.getUserMedia)
        const getUserMedia = (navigator as any).getUserMedia ||
          (navigator as any).webkitGetUserMedia ||
          (navigator as any).mozGetUserMedia ||
          (navigator as any).msGetUserMedia;

        if (getUserMedia) {
          stream = await new Promise<MediaStream>((resolve, reject) => {
            getUserMedia.call(navigator, constraints, resolve, reject);
          });
          streamRef.current = stream;
        } else {
          // Check for insecure context which is the most common reason for this to be missing
          if (window.location.protocol === 'http:' && window.location.hostname !== 'localhost' && window.location.hostname !== '127.0.0.1') {
            throw new Error('Camera access requires a secure HTTPS connection. Please use HTTPS.');
          }
          throw new Error('Your browser does not support camera access. Please try a modern browser.');
        }
      }

      // Apply advanced camera settings if supported
      const videoTrack = stream.getVideoTracks()[0];
      const capabilities = videoTrack.getCapabilities?.() as any;

      if (capabilities) {
        const settings: any = {};

        // Enable auto-focus if available
        if (capabilities.focusMode && capabilities.focusMode.includes('continuous')) {
          settings.focusMode = 'continuous';
        }

        // Enable auto-exposure
        if (capabilities.exposureMode && capabilities.exposureMode.includes('continuous')) {
          settings.exposureMode = 'continuous';
        }

        // Enable auto white balance
        if (capabilities.whiteBalanceMode && capabilities.whiteBalanceMode.includes('continuous')) {
          settings.whiteBalanceMode = 'continuous';
        }

        // Apply settings
        if (Object.keys(settings).length > 0) {
          try {
            await videoTrack.applyConstraints({ advanced: [settings] });
            console.log('✓ Applied advanced camera settings:', settings);
          } catch (e) {
            console.log('Advanced settings not fully supported, using defaults');
          }
        }
      }

      setIsCameraOpen(true);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Camera access denied';
      setError(`${errorMessage}. Please allow camera permissions and try again.`);
      console.error('Camera error:', err);
    }
  }, []);

  // Attach stream to video element when it becomes available
  useEffect(() => {
    if (isCameraOpen && streamRef.current && videoRef.current) {
      const video = videoRef.current;
      video.srcObject = streamRef.current;
      video.onloadedmetadata = () => {
        video.play().catch(e => console.error("Play error", e));
      };
    }
  }, [isCameraOpen]);

  const closeCamera = useCallback(() => {
    if (streamRef.current) {
      streamRef.current.getTracks().forEach((track) => track.stop());
      streamRef.current = null;
    }
    setIsCameraOpen(false);
  }, []);

  const mapBackendToResult = (backend: VisualDiagnosisResponse): VisualAnalysisResult => {
    const remedies = backend.ayurvedic_remedies || [];
    const recommendations = backend.recommendations || [];

    const mappedConditions: SkinCondition[] = (backend.conditions || []).map((c) => ({
      condition: c.name,
      severity: c.severity,
      confidence: c.confidence ?? backend.confidence ?? 0.5,
      causes: c.description ? [c.description] : [],
      ayurvedicRemedies: {
        internal: remedies.map((r) => `${r.name} — ${r.usage}${r.preparation ? ` (Prep: ${r.preparation})` : ''}`),
        external: [],
        lifestyle: recommendations,
        herbs: remedies.map((r) => r.name),
      },
      warnings: [],
    }));

    const overallAssessment =
      mappedConditions.length > 0
        ? `Detected: ${mappedConditions.map((c) => c.condition).join(', ')}`
        : 'No obvious abnormalities detected.';

    return {
      conditions: mappedConditions,
      overallAssessment,
      confidence: backend.confidence ?? 0.5,
      recommendations,
      backend: { analysis_type: backend.analysis_type, method: backend.method },
    };
  };

  const analyzeImage = useCallback(async (imageData: Blob | File, type: DiagnosisType) => {
    setIsAnalyzing(true);
    setError(null);

    try {
      const file = imageData instanceof File ? imageData : new File([imageData], 'diagnosis.jpg', { type: 'image/jpeg' });

      console.log(`Starting analysis for ${type}...`);
      const backend = await analyzeDiagnosis(file, type);
      console.log(`Analysis complete for ${type}:`, backend);

      setResult(mapBackendToResult(backend));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to analyze image.');
      console.error('Analysis error:', err);
    } finally {
      setIsAnalyzing(false);
    }
  }, []);

  const captureAndAnalyze = useCallback(async () => {
    if (!videoRef.current || !canvasRef.current) return;

    try {
      setIsAnalyzing(true);
      setError(null);

      const video = videoRef.current;
      const canvas = canvasRef.current;
      const context = canvas.getContext('2d');

      if (!context) throw new Error('Canvas context failed');

      // Ensure video is playing and has valid dimensions
      if (video.readyState < 2 || video.videoWidth === 0) {
        // Wait a moment for video to be ready if it's just started
        await new Promise(resolve => setTimeout(resolve, 500));
        if (video.readyState < 2 || video.videoWidth === 0) {
          throw new Error('Camera not ready. Please wait a moment and try again.');
        }
      }

      // Capture at full video resolution for best quality
      const width = video.videoWidth;
      const height = video.videoHeight;

      // Validate minimum resolution
      if (width < 640 || height < 480) {
        throw new Error('Image quality too low. Please ensure good lighting and camera focus.');
      }

      // Explicitly set canvas size to match video to avoid scaling artifacts
      canvas.width = width;
      canvas.height = height;

      // Clear previous content
      context.clearRect(0, 0, width, height);

      // Force a redraw of the current video frame
      // This ensures we capture exactly what is currently in the video element
      context.drawImage(video, 0, 0, width, height);

      // Verify we actually captured data
      const imageData = context.getImageData(0, 0, width, height);
      const data = imageData.data;

      // Check if image is all transparent/black (failed capture)
      let hasData = false;
      for (let i = 3; i < data.length; i += 400) { // Check alpha channel sparsely
        if (data[i] !== 0) {
          hasData = true;
          break;
        }
      }

      if (!hasData) {
        throw new Error('Captured image was empty. Please try again.');
      }

      let totalBrightness = 0;

      // Sample every 10th pixel for performance
      for (let i = 0; i < data.length; i += 40) {
        const r = data[i];
        const g = data[i + 1];
        const b = data[i + 2];
        totalBrightness += (r + g + b) / 3;
      }

      const avgBrightness = totalBrightness / (data.length / 40);

      // More lenient brightness validation with warnings
      if (avgBrightness < 20) {
        console.warn('⚠️ Image very dark (brightness:', avgBrightness.toFixed(0), ')');
        throw new Error('Image too dark. Please improve lighting conditions.');
      }

      if (avgBrightness > 250) {
        console.warn('⚠️ Image overexposed (brightness:', avgBrightness.toFixed(0), ')');
        throw new Error('Image overexposed. Please reduce lighting.');
      }

      // Log warnings for borderline cases but allow capture
      if (avgBrightness < 40) {
        console.warn('⚠️ Image slightly dark, but acceptable');
      }
      if (avgBrightness > 230) {
        console.warn('⚠️ Image slightly bright, but acceptable');
      }

      console.log(`✓ Image quality check passed (${width}x${height}, brightness: ${avgBrightness.toFixed(0)})`);

      // Convert to blob and analyze
      canvasRef.current.toBlob(async (blob) => {
        if (blob) {
          try {
            await analyzeImage(blob, diagnosisType);
            closeCamera();
          } catch (analyzeErr) {
            setError(analyzeErr instanceof Error ? analyzeErr.message : 'Analysis failed. Please try again.');
            setIsAnalyzing(false);
            console.error('Analysis error:', analyzeErr);
          }
        } else {
          setError('Failed to create image. Please try again.');
          setIsAnalyzing(false);
        }
      }, 'image/jpeg', 0.95);
    } catch (err) {
      // Show specific error message instead of generic one
      const errorMessage = err instanceof Error ? err.message : 'Failed to capture image. Please try again.';
      setError(errorMessage);
      setIsAnalyzing(false);
      console.error('Capture error:', err);
    }
  }, [analyzeImage, diagnosisType, closeCamera]);

  const uploadAndAnalyze = useCallback(async (file: File) => {
    try {
      setError(null);
      if (!file.type.startsWith('image/')) {
        throw new Error('Please upload an image file');
      }
      await analyzeImage(file, diagnosisType);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Upload failed');
    }
  }, [analyzeImage, diagnosisType]);

  return {
    isAnalyzing,
    isCameraOpen,
    result,
    error,
    diagnosisType,
    setDiagnosisType,
    setError,
    videoRef,
    canvasRef,
    openCamera,
    closeCamera,
    captureAndAnalyze,
    uploadAndAnalyze,
    clearResult,
  };
};

export default useVisualDiagnosis;
