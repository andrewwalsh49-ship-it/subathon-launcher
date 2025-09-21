<template>
  <div class="design-panel">
	<div class="control-group">
	  <h2>Step 4: Customize your timer's appearance</h2>
	</div>
    <h2>Design Your Timer</h2>

    <div class="form-grid">
      <!-- Preview Size Selector -->
      <label>Preview Size:
        <select v-model="previewSize">
          <option value="small">300×100</option>
          <option value="medium">400×150</option>
        </select>
      </label>

      <!-- Stream-Sized Preview -->
      <div class="preview-wrapper" :class="previewSize">
        <div class="preview-box" :style="{
          backgroundColor: computedStyle.backgroundColor,
          boxShadow: computedStyle.boxShadow,
          borderRadius: computedStyle.borderRadius,
          border: computedStyle.border,
          padding: computedStyle.padding
        }">
          <p :class="{ pulsing: isPulsing }" :style="{
            color: computedStyle.color,
            fontSize: computedStyle.fontSize,
            fontFamily: computedStyle.fontFamily,
            textAlign: computedStyle.textAlign,
            textShadow: computedStyle.textShadow
          }">
            {{ formattedTime }}
          </p>
        </div>
      </div>

      <!-- 🖋️ Text Styling -->
      <div class="control-group">
        <h3>Text Styling</h3>
        <!-- font family, size, color, alignment, outline -->
        <!-- ... unchanged controls ... -->
		<label>Font Family:
		  <select v-model="style.font_family">
			<option value="Arial">Arial</option>
			<option value="Courier New">Courier New</option>
			<option value="Georgia">Georgia</option>
			<option value="Verdana">Verdana</option>
			<option value="Roboto">Roboto</option>
			<option value="Montserrat">Montserrat</option>
			<option value="Oswald">Oswald</option>
			<option value="Bebas Neue">Bebas Neue</option>
			<option value="Lobster">Lobster</option>
			<option value="Anton">Anton</option>
			<option value="Orbitron">Orbitron</option>
			<option value="Raleway">Raleway</option>
		  </select>
		</label>

		<label>Font Size (px):
		  <input type="number" v-model.number="style.font_size" min="10" max="200" />
		</label>

		<label>Text Color:
		  <input type="color" v-model="style.text_color" />
		</label>

		<label>Alignment:
		  <select v-model="style.alignment">
			<option value="left">Left</option>
			<option value="center">Center</option>
			<option value="right">Right</option>
		  </select>
		</label>

		<label class="checkbox-row">
		  <input type="checkbox" v-model="style.text_outline" />
		  Text Outline
		</label>

		<label>Outline Color:
		  <input type="color" v-model="style.outline_color" />
		</label>
	  </div>

      <!-- 🎨 Background Styling -->
      <div class="control-group">
        <h3>Background</h3>
        <!-- background color, transparency -->
			<label>Background Color:
			  <input type="color" v-model="style.bg_color" />
			</label>

			<label class="checkbox-row">
			  <input type="checkbox" v-model="style.transparent_bg" />
			  Transparent Background
			</label>
      </div>

      <!-- 📦 Border Styling -->
      <div class="control-group">
        <h3>Border</h3>
        <!-- border toggle, color, width, style, radius -->
		<label class="checkbox-row">
		  <input type="checkbox" v-model="style.border_enabled" />
		  Show Border
		</label>

		<label>Border Color:
		  <input type="color" v-model="style.border_color" />
		</label>

		<label>Border Width (px):
		  <input type="number" v-model.number="style.border_width" min="1" max="10" />
		</label>

		<label>Border Style:
		  <select v-model="style.border_style">
			<option value="solid">Solid</option>
			<option value="dashed">Dashed</option>
			<option value="dotted">Dotted</option>
			<option value="double">Double</option>
			<option value="groove">Groove</option>
		  </select>
		</label>

		<label>Border Radius (px):
		  <input type="number" v-model.number="style.border_radius" min="0" max="50" />
		</label>
      </div>
	  


      <!-- 📐 Layout & Effects -->
      <div class="control-group">
        <h3>Layout & Effects</h3>
        <!-- padding, shadow -->
		<label>Padding (px):
		  <input type="number" v-model.number="style.padding" min="0" max="50" />
		</label>

		<label class="checkbox-row">
		  <input type="checkbox" v-model="style.box_shadow" />
		  Add Shadow
		</label>
      </div>

      <!-- 🔥 Urgency Effects -->
      <div class="control-group">
        <h3>Urgency Effects</h3>

        <label class="checkbox-row">
          <input type="checkbox" v-model="style.pulse_enabled" />
          Enable Pulsing Timer
        </label>

        <label>Pulse Threshold (seconds):
          <input type="number" v-model.number="style.pulse_threshold" min="1" max="300" />
        </label>

        <button @click="style.force_pulse = !style.force_pulse">
          {{ style.force_pulse ? 'Stop Preview' : 'Start Pulse Preview' }}
        </button>
      </div>
    </div>

    <!-- ✅ Apply button outside grid -->
    <div class="action-row">
      <button class="apply-btn" @click="submitStyle">Apply Style</button>
    </div>
  </div>
</template>
<script setup>
import { style, submitStyle } from '@composables/useStylingControls';
import { formattedTime, computedStyle, isPulsing } from '@composables/useLivePreview';
import { ref } from 'vue';

const previewSize = ref('small');
</script>
<style scoped src="@styles/designtimer.css"></style>
