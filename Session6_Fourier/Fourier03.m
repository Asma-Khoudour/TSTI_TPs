% Fourier series approximation for Function 3
% f(t) = -t for -pi < t <= 0
% f(t) = t for 0 < t <= pi

n = 100;
x = linspace(-pi,pi,1000);
f_approx = zeros(size(x));
figure; hold on;

for k = 1:n
    b_k = 2*(-1)^(k+1)/k;  % sine coefficient
    v = b_k*sin(k*x);
    plot(x,v);
    f_approx = f_approx + v;
end

plot(x,f_approx,'k','LineWidth',2);
title('Fourier Series Approximation of Function 3');
xlabel('t'); ylabel('f(t)');
grid on;