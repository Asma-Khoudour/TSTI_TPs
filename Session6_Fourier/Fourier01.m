% Fourier series approximation for Function 1
% f(t) = 0 for -pi < t <= 0
% f(t) = t for 0 < t <= pi

n = 100;                  % number of harmonics
x = linspace(-pi,pi,1000);
f_approx = zeros(size(x));

figure; hold on;

for k = 1:n
    
    % Compute Fourier coefficients
    if mod(k,2)==0
        a_k = 0;          % even terms -> a_k = 0
    else
        a_k = -2/(pi*k^2);
    end
    
    b_k = (-1)^(k+1)/k;   % sine coefficient
    
    % Single harmonic component
    v = a_k*cos(k*x) + b_k*sin(k*x);
    
    plot(x,v);            % plot each harmonic
    f_approx = f_approx + v;
end

% Add the a0/2 term
a0 = pi/2;
f_approx = f_approx + a0/2;

plot(x,f_approx,'k','LineWidth',2);
title('Fourier Series Approximation of Function 1');
xlabel('t'); ylabel('f(t)');
grid on;
