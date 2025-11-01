	% --- Example array of 10 values ---
	x = [1 2 3 4 5 6 7 8 9 10];
	
	% System Y1: average of current and previous sample
	Y1 = zeros(size(x));
	for n = 2:length(x)
	Y1(n) = 0.5 * (x(n) + x(n-1));
	end
	
	% System Y2: max of current and previous sample
	Y2 = zeros(size(x));
	for n = 2:length(x)
	Y2(n) = max([x(n), x(n-1)]);
	end
	
	disp('Y1 output for 10-value array:');
	disp(Y1);
	disp('Y2 output for 10-value array:');
	disp(Y2);
	
	% --- Apply systems to a real audio signal ---
	[y, Fs] = audioread('C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav');
	
	% System Y1 on audio
	Y1_audio = zeros(size(y));
	for n = 2:length(y)
	Y1_audio(n) = 0.5 * (y(n) + y(n-1));
	end
	
	% System Y2 on audio
	Y2_audio = zeros(size(y));
	for n = 2:length(y)
	Y2_audio(n) = max([y(n), y(n-1)]);
	end
	
	% --- Zoom parameters ---
zoom_samples = 1000; % number of samples to display

% Plot comparison with zoom
t_zoom = t(1:zoom_samples);
figure;
subplot(3,1,1);
plot(t_zoom, y(1:zoom_samples)); 
title('Original Audio Signal (Zoomed)');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

subplot(3,1,2);
plot(t_zoom, Y1_audio(1:zoom_samples)); 
title('Output Y1 (Average) - Zoomed');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

subplot(3,1,3);
plot(t_zoom, Y2_audio(1:zoom_samples)); 
title('Output Y2 (Max) - Zoomed');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;

	% Listen to processed audio
    sound(y, Fs);
	pause(length(y)/Fs + 1);
	sound(Y1_audio, Fs);
	pause(length(Y1_audio)/Fs + 1);
	sound(Y2_audio, Fs);