# Enhanced Camera Functionality for Visual Diagnosis

## Overview
The camera system has been significantly upgraded to provide accurate, high-quality image capture for medical diagnosis across all four analysis types: Skin, Eye, Tongue, and Nail.

## Key Features

### 1. **Body-Part-Specific Visual Guides**
Each analysis type now has a custom overlay that guides users to position the camera correctly:

#### Skin Analysis
- **Guide Shape**: Oval frame
- **Color Theme**: Green/Emerald
- **Instructions**:
  - Position affected area in center
  - Ensure good natural lighting
  - Keep camera steady
  - Fill the oval frame

#### Eye Analysis
- **Guide Shape**: Dual eye ovals
- **Color Theme**: Blue/Cyan
- **Instructions**:
  - Look directly at camera
  - Open eyes wide
  - Avoid shadows on face
  - Keep both eyes visible

#### Tongue Analysis
- **Guide Shape**: Oval frame
- **Color Theme**: Purple/Pink
- **Instructions**:
  - Stick tongue out fully
  - Face camera directly
  - Use bright lighting
  - Keep tongue centered

#### Nail Analysis
- **Guide Shape**: Rectangle
- **Color Theme**: Amber/Orange
- **Instructions**:
  - Show all fingernails clearly
  - Keep hand flat and steady
  - Ensure nails are in focus
  - Use natural lighting

### 2. **Enhanced Camera Quality**

#### High Resolution
- **Ideal Resolution**: 1920x1080 (Full HD)
- **Minimum Resolution**: 1280x720 (HD)
- **Aspect Ratio**: 16:9
- **Frame Rate**: 30 FPS

#### Advanced Camera Features
The system automatically enables the following features if supported by the device:

1. **Continuous Auto-Focus**
   - Keeps the image sharp as you move
   - Essential for capturing fine details like skin texture or nail ridges

2. **Continuous Auto-Exposure**
   - Automatically adjusts brightness
   - Ensures consistent lighting across different environments

3. **Continuous Auto White Balance**
   - Corrects color temperature
   - Critical for accurate color-based diagnosis (e.g., yellowing in eyes, tongue coating color)

### 3. **Real-Time Visual Feedback**

#### Capture Guidance
- **Animated overlays** show exactly where to position the body part
- **Pulsing guide frames** help users align correctly
- **Color-coded themes** make it easy to distinguish between different analysis types

#### Status Indicators
- **Ready to Capture**: Shows when camera is active and ready
- **Analyzing**: Displays progress when processing the image
- **Error States**: Clear messages if camera access is denied or other issues occur

### 4. **Optimized for Medical Imaging**

#### Image Quality Enhancements
- Higher resolution capture (up to 1920x1080)
- Better compression for detail preservation
- Automatic focus on the region of interest

#### Lighting Recommendations
- Real-time tips displayed on screen
- Guidance to use natural lighting when possible
- Warnings about shadows and glare

## Technical Implementation

### Camera Constraints
```typescript
{
  video: {
    facingMode: 'environment',      // Back camera on mobile
    width: { ideal: 1920, min: 1280 },
    height: { ideal: 1080, min: 720 },
    aspectRatio: { ideal: 16/9 },
    focusMode: 'continuous',
    exposureMode: 'continuous',
    whiteBalanceMode: 'continuous',
    frameRate: { ideal: 30 }
  }
}
```

### Overlay Component
The `CameraOverlay` component dynamically renders based on the diagnosis type:
- Skin: Oval with green theme
- Eye: Dual ovals with blue theme
- Tongue: Oval with purple theme
- Nail: Rectangle with amber theme

## User Experience Flow

1. **Select Analysis Type**
   - User chooses Skin, Eye, Tongue, or Nail

2. **Camera Opens with Guidance**
   - Specific overlay appears
   - Instructions displayed at bottom
   - Guide shape shows where to position

3. **Capture Image**
   - User aligns body part with guide
   - Clicks capture button
   - System applies auto-focus, exposure, and white balance

4. **Processing**
   - Analyzing overlay appears
   - Image sent to backend
   - ML model processes the image

5. **Results Displayed**
   - Condition identified
   - Confidence score shown
   - Ayurvedic remedies suggested

## Browser Compatibility

### Fully Supported
- Chrome/Edge (Desktop & Mobile)
- Safari (iOS 14.3+)
- Firefox (Desktop & Mobile)

### Partially Supported
- Older browsers may not support advanced camera features (auto-focus, etc.)
- System gracefully falls back to basic camera functionality

## Testing Recommendations

### For Skin Analysis
- Test with different skin tones
- Try various lighting conditions
- Capture different skin conditions (acne, eczema, etc.)

### For Eye Analysis
- Ensure both eyes are visible
- Test with and without glasses
- Verify color accuracy for conditions like jaundice

### For Tongue Analysis
- Test tongue extension guidance
- Verify coating color detection
- Check focus on tongue texture

### For Nail Analysis
- Test with all five fingers visible
- Verify nail bed color accuracy
- Check detection of ridges and discoloration

## Future Enhancements

1. **Image Quality Scoring**
   - Real-time feedback on image quality
   - Suggestions to retake if quality is poor

2. **Multi-Shot Capture**
   - Capture multiple angles
   - AI selects best image automatically

3. **Zoom Controls**
   - Digital zoom for detailed areas
   - Pinch-to-zoom on mobile

4. **Flash Control**
   - Toggle flash for low-light conditions
   - Automatic flash detection

## Files Modified

1. `src/components/CameraOverlay.tsx` - New component for visual guides
2. `src/components/VisualDiagnosis.tsx` - Integrated CameraOverlay
3. `src/hooks/useSkinDiagnosis.ts` - Enhanced camera constraints and settings
